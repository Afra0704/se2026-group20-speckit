from guided_notes import create_app
from guided_notes.db import connection
from conftest import post
from legacy_retirement_support import seed_legacy,seed_legacy_notes,old_contents,old_notes_contents


def test_restart_and_rejected_old_requests_preserve_every_old_record(classroom_app,classroom_teacher):
    with classroom_app.app_context():
        db=connection();seed_legacy(db);seed_legacy_notes(db)
        before=old_contents(db),old_notes_contents(db)
    app=create_app(dict(classroom_app.config))
    client=app.test_client()
    for path in ['/activities','/activity-memberships','/activities/legacy-0/start','/activities/legacy-0/close']:
        assert post(client,path).status_code not in (200,201,204)
    # Existing teacher cannot reach old data via retained result or notes APIs.
    for path in ['/activities/legacy-0/results','/activities/legacy-0/results.csv',
                 '/teacher/notes/export-previews/legacy-preview','/teacher/notes/operations/legacy-operation']:
        assert classroom_teacher.get(path,headers={'X-Activity-Role':'teacher'}).status_code in (403,404)
    assert post(classroom_teacher,'/teacher/notes/export-previews',activity_id='legacy-0').status_code==404
    assert app.test_cli_runner().invoke(args=['init-db']).exit_code==0
    with app.app_context():
        assert (old_contents(connection()),old_notes_contents(connection()))==before
        assert connection().execute('PRAGMA foreign_key_check').fetchall()==[]
