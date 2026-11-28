"""Explicit formal classroom setup for migrated assertions, no legacy HTTP adapter."""
from guided_notes.db import connection
from conftest import post


def create_activity(client, **body):
    body.setdefault("title","測試活動")
    app=client.application
    with app.app_context():
        row=connection().execute('SELECT course_id FROM notes_import_courses WHERE import_id=?',(body.get('import_id'),)).fetchone()
    if row: cid=row['course_id']
    else:
        response=post(client,'/teacher/courses',title='測試課程')
        if response.status_code!=201:return response
        cid=response.json['course_id']
        with app.app_context():
            known=connection().execute('SELECT 1 FROM notes_imports WHERE import_id=?',(body.get('import_id'),)).fetchone()
        if known:
            assigned=post(client,f'/teacher/notes/courses/{cid}/lectures',import_id=body['import_id'])
            if assigned.status_code!=200:return assigned
    room=post(client,f'/teacher/courses/{cid}/classrooms',title='測試課堂')
    if room.status_code!=201:return room
    return post(client,f"/teacher/classrooms/{room.json['classroom_id']}/activities",**body)


def room_for(client,aid):
    with client.application.app_context():
        row=connection().execute('SELECT c.* FROM classrooms c JOIN classroom_activities ca ON ca.classroom_id=c.id WHERE ca.activity_id=?',(aid,)).fetchone()
        return dict(row)


def control(client,aid,action):
    room=room_for(client,aid)
    return post(client,f"/teacher/classrooms/{room['id']}/activities/{aid}/{action}")


def state(client,aid,**kwargs):
    room=room_for(client,aid)
    headers=dict(kwargs.pop('headers',{}))
    with client.session_transaction() as session:
        if 'teacher_grant' in session and 'X-Activity-Role' not in headers:headers['X-Activity-Role']='teacher'
    return client.get(f"/classrooms/{room['id']}/state",headers=headers,**kwargs)


def results(client,aid,**kwargs):
    headers=dict(kwargs.pop('headers',{}))
    with client.session_transaction() as session:
        if 'teacher_grant' in session and 'X-Activity-Role' not in headers:headers['X-Activity-Role']='teacher'
    return client.get(f'/activities/{aid}/results',headers=headers,**kwargs)
