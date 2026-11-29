from formal_support import create_activity, control, state as formal_state, results
from conftest import post


def test_teacher_controls_lifecycle(app, teacher, activity):
    url = f"/activities/{activity['activity_id']}"
    other = app.test_client()
    assert post(other, "/teacher/session", username="other", password="test-password").status_code == 204
    assert control(other, (url).rsplit('/', 1)[-1], 'start').status_code == 404
    assert formal_state(teacher, (url).rsplit('/', 1)[-1]).json["activity"]["phase"] == "PREPARING"
    assert control(teacher, (url).rsplit('/', 1)[-1], 'start').json["phase"] == "LIVE"
    assert control(teacher, (url).rsplit('/', 1)[-1], 'finish').json["phase"] == "CLOSED"
    assert control(teacher, (url).rsplit('/', 1)[-1], 'start').status_code == 409
    assert formal_state(teacher, (url).rsplit('/', 1)[-1]).json["activity"]["phase_version"] == 2


def test_csrf_required(teacher):
    assert teacher.post("/activities", json={"import_id": "11111111-1111-4111-8111-111111111111", "import_version": 1}).status_code == 403


def test_teacher_login_survives_student_join_in_same_browser(teacher, activity):
    url = f"/activities/{activity['activity_id']}"
    joined = post(teacher, "/classroom-memberships", code=activity["code"], group_name="1")
    assert joined.status_code == 201
    assert control(teacher, (url).rsplit('/', 1)[-1], 'start').status_code == 200
    assert formal_state(teacher, (url).rsplit('/', 1)[-1], headers={'X-Activity-Role': 'teacher'}).json["activity"]["role"] == "teacher"
    assert formal_state(teacher, (url).rsplit('/', 1)[-1], headers={'X-Activity-Role': 'student'}).json["activity"]["group_name"] == "第 1 組"
