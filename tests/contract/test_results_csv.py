import csv
from io import StringIO

from classroom_tab_support import activate_tab, browser_tabs, join_tab
from conftest import post
from quiz_support import published_quiz


def test_csv_requires_original_teacher_even_with_forged_role(classroom_app, classroom_teacher, classroom_setup):
    _, room = classroom_setup
    activity, _ = published_quiz(classroom_app, classroom_teacher, classroom_setup)
    aid = activity['activity_id']
    path = f'/activities/{aid}/results.csv'
    preparing = classroom_teacher.get(path)
    assert preparing.status_code == 409 and preparing.json['error'] == 'ACTIVITY_NOT_ENDED'
    assert post(classroom_teacher, f"/teacher/classrooms/{room['classroom_id']}/activities/{aid}/finish").status_code == 200
    anonymous = classroom_app.test_client()
    student, _ = browser_tabs(classroom_app)
    student_headers = activate_tab(student, join_tab(student, room, '1'))
    for client, headers in ((anonymous, {}), (student, student_headers)):
        denied = client.get(path, headers={**headers, 'X-Activity-Role': 'teacher'})
        assert denied.status_code in (401, 403)
        assert 'Content-Disposition' not in denied.headers
    classroom_teacher.get('/student')
    simultaneous = activate_tab(classroom_teacher, join_tab(classroom_teacher, room, '1'))
    response = classroom_teacher.get(path, headers={**simultaneous, 'X-Activity-Role': 'student'})
    assert response.status_code == 200
    assert response.mimetype == 'text/csv'
    assert response.headers['Cache-Control'] == 'no-store'
    assert aid in response.headers['Content-Disposition']
    assert response.data.startswith(b'\xef\xbb\xbf')
    reader = csv.DictReader(StringIO(response.data.decode('utf-8-sig'), newline=''))
    assert reader.fieldnames == [
        '課程名稱', '課堂名稱', '活動名稱', '活動識別', '結果版本', '題號', '題目識別',
        '小題標號', '小題識別', '組別', '答案', '搶答順位', '是否勝組', '作答狀態',
    ]
    rows = list(reader)
    assert rows and all(row['作答狀態'] == '無人作答' for row in rows)
    assert all(row['小題識別'] and not row['組別'] for row in rows)

def test_csv_rechecks_authorization_after_recovery(classroom_app, classroom_teacher, classroom_setup, monkeypatch):
    from guided_notes.db import connection
    from guided_notes.quiz import results_csv
    from guided_notes.quiz.settlement import queue

    activity, _ = published_quiz(classroom_app, classroom_teacher, classroom_setup)
    aid = activity['activity_id']
    with classroom_app.app_context():
        db = connection()
        db.execute("UPDATE activities SET phase='CLOSED' WHERE id=?", (aid,))
        queue(db, aid)
    path = f'/activities/{aid}/results.csv'
    other = classroom_app.test_client()
    assert post(other, '/teacher/session', username='other', password='test-password').status_code == 204
    calls = []

    def revoke_access(activity_id):
        db = connection()
        assert not db.in_transaction
        calls.append(activity_id)
        db.execute("UPDATE courses SET teacher_id=(SELECT id FROM teachers WHERE username='other')")

    monkeypatch.setattr(results_csv, 'try_pending', revoke_access)
    assert other.get(path).status_code in (403, 404)
    assert not calls
    response = classroom_teacher.get(path)
    assert response.status_code in (403, 404)
    assert 'Content-Disposition' not in response.headers
    assert calls == [aid]

def test_unready_and_invalid_exports_never_attach_a_file(classroom_app, classroom_teacher, classroom_setup, monkeypatch):
    from guided_notes.db import connection
    from guided_notes.quiz import results_csv
    from guided_notes.quiz.settlement import queue

    _, room = classroom_setup
    activity, _ = published_quiz(classroom_app, classroom_teacher, classroom_setup)
    aid = activity['activity_id']
    path = f'/activities/{aid}/results.csv'

    def check(status, code, url=path):
        response = classroom_teacher.get(url)
        assert response.status_code == status
        assert response.json['error'] == code
        assert 'Content-Disposition' not in response.headers

    check(404, 'ACTIVITY_NOT_FOUND', '/activities/missing/results.csv')
    assert post(classroom_teacher, f"/teacher/classrooms/{room['classroom_id']}/activities/{aid}/start").status_code == 200
    check(409, 'ACTIVITY_NOT_ENDED')
    with classroom_app.app_context():
        db = connection()
        db.execute("UPDATE activities SET phase='CLOSED' WHERE id=?", (aid,))
    check(409, 'RESULT_UNAVAILABLE')
    with classroom_app.app_context():
        queue(connection(), aid)
    monkeypatch.setattr(results_csv, 'try_pending', lambda _aid: None)
    check(409, 'RESULT_NOT_READY')
    with classroom_app.app_context():
        connection().execute("UPDATE quiz_settlements SET result_version='invalid',snapshot='{}',results='[]'")
    check(422, 'RESULT_INVALID')


def test_safe_text_representation_and_filename():
    from guided_notes.quiz.results_csv import filename, safe_cell

    for value in ('=文字', ' ＋文字', '\t原文', ' \ufeff＠文字'):
        assert safe_cell(value) == "'" + value
    literal = ' 中文,"原文"\r\n第二列 ' + '長' * 3000
    assert safe_cell(literal) == literal
    assert filename('sample') == 'results-sample.csv'
    unsafe = filename('../課堂\r\nid')
    assert unsafe.endswith('.csv') and all(char.isascii() and (char.isalnum() or char in '._-') for char in unsafe)
    assert unsafe != filename('../課堂\nid')
