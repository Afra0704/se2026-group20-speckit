import csv
from io import StringIO
import json
from uuid import uuid4
import pytest

from catalog_support import seed_published
from conftest import post
from guided_notes.db import connection
from quiz_support import published_quiz, submit_question


def test_export_pins_effective_answers_and_original_empty_items(
        classroom_app, classroom_teacher, classroom_setup, monkeypatch):
    course, room = classroom_setup
    rid = room['classroom_id']
    activities = f'/teacher/classrooms/{rid}/activities'
    first, second = (classroom_app.test_client() for _ in range(2))
    for student, number in ((first, '1'), (second, '2')):
        assert post(student, '/classroom-memberships', code=room['code'], group_name=number).status_code == 201
    activity, questions = published_quiz(classroom_app, classroom_teacher, classroom_setup)
    aid = activity['activity_id']
    question = max(questions, key=lambda q: len(q['items']))
    old = str(uuid4())
    assert post(classroom_teacher, f'{activities}/{aid}/start').status_code == 200
    assert submit_question(first, aid, question, key=old, answer='舊答案').status_code == 201
    assert submit_question(second, aid, question, answer='第二組').status_code == 201
    literal = ' ＝安全測試,"中文"\n第二列 '
    assert submit_question(first, aid, question, answer=literal).status_code == 201
    assert submit_question(first, aid, question, key=old, answer='舊答案').status_code == 201
    assert post(classroom_teacher, f'{activities}/{aid}/finish').status_code == 200

    # Latest master shows every send, but CSV still projects only effective answers.
    history = classroom_teacher.get(f'/activities/{aid}/results', headers={'X-Activity-Role':'teacher'}).json
    sends = next(row for row in history['submissions'] if row['question_id'] == question['question_id'])
    assert len(sends['groups']) == 3  # replaying the original key is not another send

    path = f'/activities/{aid}/results.csv'
    response = classroom_teacher.get(path)
    assert response.status_code == 200
    rows = list(csv.DictReader(StringIO(response.data.decode('utf-8-sig'), newline='')))
    answered = [r for r in rows if r['題目識別'] == question['question_id']]
    size = len(question['items'])
    assert len(answered) == size * 2
    assert [(r['組別'], r['搶答順位'], r['是否勝組']) for r in answered] == (
        [('第 2 組', '1', '是')] * size + [('第 1 組', '2', '否')] * size
    )
    assert [r['答案'] for r in answered[size:]] == ["'" + literal] * size
    expected_empty = [i['item_id'] for q in questions if q != question for i in q['items']]
    assert [r['小題識別'] for r in rows if r['作答狀態'] == '無人作答'] == expected_empty

    # A new participant and a changed external catalog do not supply export data.
    late = classroom_app.test_client()
    assert post(late, '/classroom-memberships', code=room['code'], group_name='3').status_code == 201
    classroom_app.config['GET_COURSE_CATALOG'] = lambda *args: {}
    assert classroom_teacher.get(path).data == response.data
    with classroom_app.app_context():
        db = connection()
        original = db.execute(
            'SELECT import_id FROM activities WHERE id=?', (aid,),
        ).fetchone()['import_id']
        catalog = json.loads(db.execute(
            'SELECT dto FROM notes_catalogs WHERE import_id=? AND version=1', (original,),
        ).fetchone()['dto'])
        catalog['import_version'] = 2
        catalog['questions'] = catalog['questions'][:1]
        seed_published(1, catalog, course['course_id'])
    assert classroom_teacher.get(path).data == response.data
    other, _ = published_quiz(classroom_app, classroom_teacher, classroom_setup)
    assert other['activity_id'] != aid
    assert post(classroom_teacher, f'{activities}/{other["activity_id"]}/finish').status_code == 200
    assert post(classroom_teacher, f'/teacher/classrooms/{rid}/close', confirm=True).status_code == 200
    assert post(classroom_teacher,
                f"/teacher/notes/courses/{course['course_id']}/lectures/{original}/versions/1/remove",
                confirm=True).status_code == 200
    assert classroom_teacher.get(path).data == response.data
    assert post(classroom_teacher, f"/teacher/notes/courses/{course['course_id']}/lectures/{original}/remove",
                confirm=True).status_code == 200
    monkeypatch.setattr('guided_notes.activities.classroom_routes.make_room_code', lambda: room['code'])
    new_room = post(classroom_teacher, f"/teacher/courses/{course['course_id']}/classrooms", title='新堂')
    assert new_room.status_code == 201 and new_room.json['code'] == room['code']
    assert classroom_teacher.get(path).data == response.data
    assert classroom_teacher.get(f'/activities/{other["activity_id"]}/results.csv').data != response.data


@pytest.mark.parametrize('layout,expected_items', [('single', 1), ('moved', 3)])
def test_csv_reads_pinned_import_for_other_layouts(classroom_app, classroom_teacher, layout, expected_items):
    from test_import_routes import MutableSheets, URL

    gateway = MutableSheets()
    gateway.sheet = gateway.layouts[layout]
    classroom_app.config.update(NOTES_GATEWAY=gateway, LIST_COURSE_CATALOGS=None,
                               GET_COURSE_CATALOG=None, GET_CATALOG=None)
    course = post(classroom_teacher, '/teacher/courses', title='CSV版型回歸').json
    preview = post(classroom_teacher, '/teacher/notes/import-previews', spreadsheet_url=URL,
                   sheet_id=7, course_id=course['course_id'])
    assert preview.status_code == 201, preview.text
    saved = post(classroom_teacher,
                 f"/teacher/notes/import-previews/{preview.json['preview_id']}/confirm", confirm=True)
    assert saved.status_code == 200, saved.text
    catalog = saved.json
    room = post(classroom_teacher, f"/teacher/courses/{course['course_id']}/classrooms", title=layout).json
    root = f"/teacher/classrooms/{room['classroom_id']}/activities"
    created = post(classroom_teacher, root, import_id=catalog['import_id'], import_version=1, title=layout)
    assert created.status_code == 201, created.text
    aid = created.json['activity_id']
    student = classroom_app.test_client()
    assert post(student, '/classroom-memberships', code=room['code'], group_name='1').status_code == 201
    assert post(classroom_teacher, f'{root}/{aid}/start').status_code == 200
    literal = '  中文,"保留"\n第二行  '
    for question in catalog['questions']:
        assert submit_question(student, aid, question, answer=literal).status_code == 201
    assert post(classroom_teacher, f'{root}/{aid}/finish').status_code == 200
    path = f'/activities/{aid}/results.csv'
    response = classroom_teacher.get(path)
    assert response.status_code == 200, response.text
    rows = list(csv.DictReader(StringIO(response.data.decode('utf-8-sig'), newline='')))
    assert len(rows) == expected_items
    assert all(len(row) == 14 and row['答案'] == literal and row['組別'] == '第 1 組'
               and row['搶答順位'] == '1' and row['是否勝組'] == '是' for row in rows)
    assert [row['小題識別'] for row in rows] == [item['item_id'] for q in catalog['questions'] for item in q['items']]
    calls = list(gateway.calls)
    gateway.sheet = gateway.layouts['mixed']
    assert classroom_teacher.get(path).data == response.data
    assert gateway.calls == calls  # CSV neither rereads nor writes the changed source.
