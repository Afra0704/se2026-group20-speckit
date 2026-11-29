import pytest
from conftest import post
from guided_notes import create_app


@pytest.mark.parametrize('flag',[None,'0','1'])
def test_old_flag_never_enables_old_product(tmp_path,monkeypatch,flag):
    if flag is None: monkeypatch.delenv('GUIDED_NOTES_CLASSROOM_MODE',raising=False)
    else: monkeypatch.setenv('GUIDED_NOTES_CLASSROOM_MODE',flag)
    app=create_app(dict(TESTING=True,TEACHER_AUTH_MODE='test_password',SECRET_KEY='test',
                        CLASSROOM_MODE=False,DATABASE=str(tmp_path/'flags.sqlite3')))
    paths={r.rule for r in app.url_map.iter_rules()}
    assert '/classroom-memberships' in paths
    for path in ['/activities','/activity-memberships','/activities/<activity_id>/state',
                 '/activities/<activity_id>/start','/activities/<activity_id>/close',
                 '/activities/<activity_id>/result-access']:
        assert path not in paths
    assert b'activity-sync.js' not in app.test_client().get('/student').data


@pytest.mark.parametrize('csrf',[True,False])
def test_retired_endpoints_cannot_operate(classroom_teacher,csrf):
    for path in ['/activities','/activity-memberships','/activities/legacy/start',
                 '/activities/legacy/close','/activities/legacy/result-access']:
        response=post(classroom_teacher,path) if csrf else classroom_teacher.post(path,json={})
        assert response.status_code in (400,401,403,404,405,410)
        assert not response.is_json or 'old-answer' not in str(response.json)
    assert classroom_teacher.get('/activities/legacy/state').status_code==404
