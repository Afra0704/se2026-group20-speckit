from guided_notes.db import connection
from guided_notes.quiz import settlement
from legacy_retirement_support import seed_legacy,old_contents


def test_old_pending_never_published_or_starves_formal(classroom_app,monkeypatch):
    with classroom_app.app_context():
        db=connection();seed_legacy(db)
        db.execute("INSERT INTO courses(id,teacher_id,title) VALUES('scope-course',1,'scope')")
        db.execute("INSERT INTO classrooms(id,course_id,title,code) VALUES('scope-room','scope-course','scope','ZZ999')")
        db.execute("INSERT INTO activities(id,teacher_id,code,import_id,import_version,phase) VALUES('formal',1,'formal','iid',1,'CLOSED')")
        db.execute("INSERT INTO classroom_activities(activity_id,classroom_id,title) VALUES('formal','scope-room','formal')")
        db.execute("INSERT INTO quiz_settlements(activity_id) VALUES('formal')")
        before=old_contents(db);seen=[]
        monkeypatch.setattr(settlement,'try_pending',lambda aid:seen.append(aid))
        settlement.recover_pending(limit=1)
        assert seen==['formal']
        settlement.publish(db,'legacy-0')
        assert old_contents(db)==before
