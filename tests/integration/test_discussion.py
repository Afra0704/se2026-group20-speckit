import json
from uuid import uuid4

import pytest

from conftest import post
from guided_notes.db import connection
from quiz_support import published_quiz, submit_question


@pytest.fixture
def discussion(classroom_app, classroom_teacher, classroom_setup):
    activity, questions = published_quiz(classroom_app, classroom_teacher, classroom_setup)
    rid, aid = activity['classroom_id'], activity['activity_id']
    students, gids = [], []
    for name in ('1', '2'):
        client = classroom_app.test_client()
        joined = post(client, '/classroom-memberships', code=activity['code'], group_name=name)
        gids.append(joined.json['group_id'])
        students.append(client)
    root = f'/teacher/classrooms/{rid}/discussion'
    lifecycle = f'/teacher/classrooms/{rid}/activities/{aid}'
    assert post(classroom_teacher, lifecycle+'/start').status_code == 200
    for question in questions:
        for n, student in enumerate(students):
            assert submit_question(student, aid, question, key=str(uuid4()), answer=f'組{n+1}初稿').status_code == 201
        assert submit_question(students[0], aid, question, key=str(uuid4()), answer='最後答案\n<script>文字</script>').status_code == 201
    assert post(classroom_teacher, lifecycle+'/finish').status_code == 200
    return dict(app=classroom_app, teacher=classroom_teacher, students=students, gids=gids,
                root=root, rid=rid, aid=aid, questions=questions)


def publish(d, version=0, **changes):
    body = dict(expected_version=version, activity_id=d['aid'],
                question_id=d['questions'][0]['question_id'], group_ids=d['gids'])
    body.update(changes)
    return post(d['teacher'], d['root'], **body)


def test_publish_complete_set_and_private_projection(discussion):
    d = discussion
    candidates = d['teacher'].get(d['root']+'/candidates', query_string={'activity_id':d['aid']})
    assert candidates.status_code == 200, candidates.json
    assert all(len(q['groups']) == 2 for q in candidates.json['questions'])
    assert all(g['items'][0]['answer_text'] == '最後答案\n<script>文字</script>'
               for q in candidates.json['questions'] for g in q['groups'] if g['group_id'] == d['gids'][0])
    q = next(q for q in d['questions'] if len(q['items']) > 1)
    response = publish(d, question_id=q['question_id'])
    assert response.status_code == 200, response.json
    assert response.json['version'] == 1
    wall = response.json['wall']
    assert set(wall) == {'display_number', 'items', 'cards'}
    assert all(set(i) == {'subitem_label', 'prompt_text'} for i in wall['items'])
    for card in wall['cards']:
        assert set(card) == {'label', 'answers'}
        assert len(card['answers']) == len(q['items'])
        assert all(set(a) == {'subitem_label', 'answer_text'} for a in card['answers'])
    for student in d['students']:
        state = student.get(f"/classrooms/{d['rid']}/state").json
        assert state['discussion'] == response.json
        assert student.get(f"/activities/{d['aid']}/results").json == {'status':'discussion', 'results':[]}
        assert student.get(f"/classrooms/{d['rid']}/results").json == {'status':'discussion','activities':[]}
    teacher_result = d['teacher'].get(f"/activities/{d['aid']}/results", headers={'X-Activity-Role':'teacher'})
    assert teacher_result.json['status'] == 'settled'
    assert d['teacher'].get(f"/activities/{d['aid']}/results.csv").status_code == 200


def test_stale_operations_and_invalid_selection_preserve_wall(discussion):
    d = discussion
    wall = publish(d).json
    assert publish(d).json['error'] == 'DISCUSSION_STALE'
    assert post(d['teacher'], d['root']+'/close', expected_version=0).json['error'] == 'DISCUSSION_STALE'
    for groups in ([], [d['gids'][0]]*2, [99999], ['1'], [True]):
        assert publish(d, 1, group_ids=groups).status_code == 400
    assert d['teacher'].get(d['root']).json == wall
    closed = post(d['teacher'], d['root']+'/close', expected_version=1)
    assert closed.json == {'version':2, 'visible':False, 'wall':None}
    assert d['students'][0].get(f"/activities/{d['aid']}/results").json['status'] == 'settled'


@pytest.mark.parametrize('action', ['new', 'close', 'start'])
def test_lifecycle_retracts_in_same_transaction(discussion, action):
    d = discussion
    assert publish(d).status_code == 200
    if action == 'close':
        assert post(d['teacher'], f"/teacher/classrooms/{d['rid']}/close", confirm=True).status_code == 200
        assert d['students'][0].get(f"/classrooms/{d['rid']}/state").json['classroom_state'] == 'CLOSED'
    else:
        with d['app'].app_context():
            a = connection().execute('SELECT import_id,import_version FROM activities WHERE id=?',(d['aid'],)).fetchone()
        created = post(d['teacher'], f"/teacher/classrooms/{d['rid']}/activities", **dict(a), title='Next')
        assert created.status_code == 201
        if action == 'start':
            assert post(d['teacher'], f"/teacher/classrooms/{d['rid']}/activities/{created.json['activity_id']}/start").status_code == 200
    status = d['teacher'].get(d['root']).json
    assert status['version'] > 1 and status['visible'] is False and status['wall'] is None
    assert publish(d, 1).status_code == 409


def test_management_authorization_and_csrf(discussion):
    d = discussion
    other = d['app'].test_client()
    post(other, '/teacher/session', username='other', password='test-password')
    anonymous = d['app'].test_client()
    for client in [*d['students'], other, anonymous]:
        assert client.get(d['root']).status_code in (401,403,404)
        assert client.get(d['root']+'/candidates', query_string={'activity_id':d['aid']}).status_code in (401,403,404)
        assert post(client, d['root'], expected_version=0, activity_id=d['aid'],
                    question_id=d['questions'][0]['question_id'],group_ids=d['gids']).status_code in (401,403,404)
    assert d['teacher'].post(d['root'], json={}).status_code == 403


def test_foreign_activity_and_missing_display_rejected(discussion):
    d = discussion
    course = post(d['teacher'], '/teacher/courses', title='Other').json
    room = post(d['teacher'], f"/teacher/courses/{course['course_id']}/classrooms", title='Other').json
    assert post(d['teacher'], f"/teacher/classrooms/{room['classroom_id']}/discussion",
                expected_version=0,activity_id=d['aid'],question_id=d['questions'][0]['question_id'],
                group_ids=d['gids']).status_code == 403
    assert publish(d, question_id='missing').status_code == 400
    with d['app'].app_context():
        connection().execute('DROP TRIGGER activity_displays_no_delete')
        connection().execute('DELETE FROM activity_displays WHERE activity_id=?', (d['aid'],))
    assert publish(d).json['error'] == 'DISPLAY_CONTENT_MISMATCH'


def test_preview_exact_order_and_result_unchanged_after_restart(discussion):
    from guided_notes import create_app
    d = discussion
    before = d['teacher'].get(f"/activities/{d['aid']}/results.csv").data
    choices = d['teacher'].get(d['root']+'/candidates', query_string={'activity_id':d['aid']}).json
    first = choices['questions'][0]
    expected = [g['items'] for g in first['groups']]
    result = publish(d).json
    assert [c['answers'] for c in result['wall']['cards']] == expected
    assert d['teacher'].get(f"/activities/{d['aid']}/results.csv").data == before
    create_app(dict(d['app'].config))
    assert d['teacher'].get(d['root']).json == result
    assert d['teacher'].get(f"/activities/{d['aid']}/results.csv").data == before


def test_pending_and_no_answers_are_not_published(discussion):
    d = discussion
    d['app'].config['GET_SETTLED_RESULTS'] = lambda *args:None
    assert publish(d).json['error'] == 'RESULT_NOT_READY'


def test_no_answers_cannot_publish(classroom_app, classroom_teacher, classroom_setup):
    activity, questions = published_quiz(classroom_app, classroom_teacher, classroom_setup)
    rid, aid = activity['classroom_id'], activity['activity_id']
    post(classroom_teacher,f'/teacher/classrooms/{rid}/activities/{aid}/finish')
    root = f'/teacher/classrooms/{rid}/discussion'
    data = classroom_teacher.get(root+'/candidates',query_string={'activity_id':aid}).json
    assert all(q['groups'] == [] for q in data['questions'])
    response = post(classroom_teacher,root,expected_version=0,activity_id=aid,
                    question_id=questions[0]['question_id'],group_ids=[1])
    assert response.status_code == 400


def test_concurrent_teachers_cannot_overwrite_same_version(discussion):
    from concurrent.futures import ThreadPoolExecutor
    d = discussion
    second = d['app'].test_client()
    post(second, '/teacher/session', username='teacher', password='test-password')
    body = dict(expected_version=0,activity_id=d['aid'],question_id=d['questions'][0]['question_id'],group_ids=d['gids'])
    with ThreadPoolExecutor(2) as pool:
        responses = list(pool.map(lambda client:post(client,d['root'],**body), [d['teacher'],second]))
    assert sorted(r.status_code for r in responses) == [200,409]
    assert next(r for r in responses if r.status_code == 409).json['error'] == 'DISCUSSION_STALE'
    assert d['teacher'].get(d['root']).json['version'] == 1


def test_reused_classroom_code_does_not_transfer_wall_or_student_authority(discussion, monkeypatch):
    from guided_notes.activities import classroom_routes
    d = discussion
    assert publish(d).status_code == 200
    with d['app'].app_context():
        old = dict(connection().execute('SELECT course_id,code FROM classrooms WHERE id=?',(d['rid'],)).fetchone())
    assert post(d['teacher'],f"/teacher/classrooms/{d['rid']}/close",confirm=True).status_code == 200
    monkeypatch.setattr(classroom_routes, 'make_room_code', lambda:old['code'])
    created = post(d['teacher'],f"/teacher/courses/{old['course_id']}/classrooms",title='Reused code')
    assert created.status_code == 201
    new = created.json
    assert new['code'] == old['code'] and new['classroom_id'] != d['rid']
    new_root = f"/teacher/classrooms/{new['classroom_id']}/discussion"
    assert d['teacher'].get(new_root).json == {'version':0,'visible':False,'wall':None}
    student = d['students'][0]
    assert student.get(f"/classrooms/{d['rid']}/state").json['classroom_state'] == 'CLOSED'
    assert student.get(f"/classrooms/{new['classroom_id']}/state").status_code == 403
    assert post(student,'/classroom-memberships',code=new['code'],group_name='1').status_code == 201
    current = student.get(f"/classrooms/{new['classroom_id']}/state").json
    assert current['discussion'] == {'version':0,'visible':False,'wall':None}
    assert current['activity'] is None
    assert post(d['teacher'],new_root,expected_version=0,activity_id=d['aid'],
                question_id=d['questions'][0]['question_id'],group_ids=d['gids']).status_code == 403
