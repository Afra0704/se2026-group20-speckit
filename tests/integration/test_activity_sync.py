from formal_support import create_activity, control, state, results
from conftest import post


def test_three_clients_see_current_phase(app, teacher, activity):
    groups = [app.test_client(), app.test_client()]
    for name, client in zip(("1", "2"), groups):
        assert post(client, "/classroom-memberships", code=activity["code"], group_name=name).status_code == 201
    url = f"/activities/{activity['activity_id']}"
    for version, (action, phase) in enumerate((("start", "LIVE"), ("close", "CLOSED")), 1):
        assert control(teacher,activity["activity_id"],"finish" if action=="close" else action).status_code == 200
        for client in (teacher, *groups):
            response = state(client, (url).rsplit('/', 1)[-1])
            assert response.json["activity"]["phase"] == phase
            assert response.json["activity"]["phase_version"] == version
            assert response.headers["Cache-Control"] == "no-store"
