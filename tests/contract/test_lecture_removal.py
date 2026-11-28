from google_support import google_app, google_teacher, post, login
from workspace_support import flow, Sheets, path
from guided_notes.db import connection
import json


def save(teacher,fid):
    post(teacher,path(fid,'read'))
    pid=post(teacher,path(fid,'previews'),choice_revision=1,sheet_id=7,name_mode='source').json['preview_id']
    result=post(teacher,path(fid,'confirm'),confirm=True,preview_id=pid)
    assert result.status_code==200,result.text
    return result.json['catalog'],pid


def test_remove_hides_all_versions_keeps_history(google_app,google_teacher,flow):
    catalog,pid=save(google_teacher,flow);iid=catalog['import_id']
    cid=google_teacher.get(path(flow),headers={'Accept':'application/json'}).json['course_id']
    room=post(google_teacher,f'/teacher/courses/{cid}/classrooms',title='上午').json['classroom_id']
    activity=post(google_teacher,f'/teacher/classrooms/{room}/activities',import_id=iid,import_version=1)
    assert activity.status_code==201,activity.text
    aid=activity.json['activity_id']
    remove=f'/teacher/notes/courses/{cid}/lectures/{iid}/remove'
    assert post(google_teacher,remove,confirm=False).status_code==400
    assert post(google_teacher,remove,confirm=True).status_code==200
    assert post(google_teacher,remove,confirm=True).status_code==200
    assert google_teacher.get(f'/teacher/courses/{cid}/catalogs').json['lectures']==[]
    assert google_teacher.get(f'/teacher/notes/catalogs/{iid}/versions/1').status_code==410
    assert post(google_teacher,f'/teacher/notes/import-previews/{pid}/confirm',confirm=True).status_code==410
    history=google_teacher.get(f'/teacher/workspace/activities/{aid}/lecture')
    assert history.status_code==200 and '已移除' in history.text
    assert post(google_teacher,f'/teacher/classrooms/{room}/activities/{aid}/start').status_code==200
    assert post(google_teacher,f'/teacher/classrooms/{room}/activities/{aid}/finish').status_code==200
    assert post(google_teacher,f'/teacher/classrooms/{room}/activities',import_id=iid,import_version=1).status_code==410
    other=login(google_app.test_client(),google_app,'B')
    assert post(other,remove,confirm=True).status_code==404
    with google_app.app_context():
        assert connection().execute('SELECT count(*) FROM notes_catalogs WHERE import_id=?',(iid,)).fetchone()[0]==1


def test_remove_one_version_preserves_other_versions_and_activity(google_app,google_teacher,flow):
    catalog,_=save(google_teacher,flow);iid=catalog['import_id']
    cid=google_teacher.get(path(flow),headers={'Accept':'application/json'}).json['course_id']
    room=post(google_teacher,f'/teacher/courses/{cid}/classrooms',title='上午').json['classroom_id']
    activity=post(google_teacher,f'/teacher/classrooms/{room}/activities',import_id=iid,import_version=1).json
    with google_app.app_context():
        db=connection()
        dto=dict(catalog,import_version=2)
        db.execute('''INSERT INTO notes_catalogs SELECT import_id,2,?,recognized,semantic_hash,structure_hash,value_hash,confirmed_at
                      FROM notes_catalogs WHERE import_id=? AND version=1''',(json.dumps(dto),iid))
    route=f'/teacher/notes/courses/{cid}/lectures/{iid}/versions/1/remove'
    assert post(google_teacher,route,confirm=False).status_code==400
    other=login(google_app.test_client(),google_app,'B')
    assert post(other,route,confirm=True).status_code==404
    for _ in range(2):assert post(google_teacher,route,confirm=True).status_code==200
    lectures=google_teacher.get(f'/teacher/courses/{cid}/catalogs').json['lectures']
    assert [v['import_version'] for v in lectures[0]['versions']]==[2]
    assert google_teacher.get(f'/teacher/notes/catalogs/{iid}/versions/1').status_code==410
    assert google_teacher.get(f'/teacher/notes/catalogs/{iid}/versions/2',headers={'Accept':'application/json'}).status_code==200
    aid=activity['activity_id']
    history=google_teacher.get(f'/teacher/workspace/activities/{aid}/lecture')
    assert history.status_code==200 and '已移除' in history.text
    assert post(google_teacher,f'/teacher/classrooms/{room}/activities/{aid}/start').status_code==200
    assert post(google_teacher,f'/teacher/classrooms/{room}/activities/{aid}/finish').status_code==200
    assert post(google_teacher,f'/teacher/classrooms/{room}/activities',import_id=iid,import_version=1).status_code==410
    assert post(google_teacher,route.replace('/1/','/99/'),confirm=True).status_code==404


def test_version_removal_schema_upgrade_preserves_existing_data_and_is_repeatable(google_app,google_teacher,flow):
    from guided_notes.notes.repository import init_schema
    catalog,_=save(google_teacher,flow)
    with google_app.app_context():
        db=connection()
        before={table:[tuple(r) for r in db.execute('SELECT * FROM '+table)]
                for table in ('teachers','courses','notes_catalogs','notes_sources')}
        # The fixture alone simulates the pre-feature schema; no user DB is used.
        db.execute('DROP TRIGGER notes_removed_version_no_activity')
        db.execute('DROP TABLE notes_version_removals')
        init_schema();init_schema()
        assert {table:[tuple(r) for r in db.execute('SELECT * FROM '+table)] for table in before}==before
        assert db.execute('SELECT count(*) FROM notes_version_removals').fetchone()[0]==0
        assert db.execute('SELECT import_id FROM notes_catalogs').fetchone()[0]==catalog['import_id']
