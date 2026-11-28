from guided_notes import create_app
from guided_notes.db import connection
from legacy_retirement_support import seed_legacy,old_contents


def test_mixed_database_can_restart_without_mutating_old_rows(classroom_app):
    with classroom_app.app_context():
        seed_legacy(connection());before=old_contents(connection())
    restarted=create_app(dict(classroom_app.config))
    with restarted.app_context():
        assert old_contents(connection())==before
        assert connection().execute('PRAGMA foreign_key_check').fetchall()==[]
