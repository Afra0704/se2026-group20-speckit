"""Synthetic old rows in a formal DB; no old application or real credentials."""
import json
from guided_notes.db import connection


def seed_legacy(db, count=18):
    db.execute("INSERT OR IGNORE INTO teachers(id,username,password_hash) VALUES(900,'legacy-only','synthetic')")
    for n in range(count):
        aid=f'legacy-{n}'
        db.execute("INSERT INTO activities(id,teacher_id,code,import_id,import_version,phase) VALUES(?,900,?,'old-import',1,'CLOSED')",(aid,aid))
        db.execute("INSERT INTO quiz_settlements(activity_id) VALUES(?)",(aid,))
    db.execute("INSERT INTO questions VALUES('legacy-0','old-q',0,?)",(json.dumps({'private':'old-answer'}),))
    db.execute("INSERT INTO activity_groups(id,activity_id,name) VALUES(900,'legacy-0','old-group')")
    db.execute("INSERT INTO memberships(id,activity_id,group_id,proof,expires) VALUES(900,'legacy-0',900,'old-proof',9999999999)")
    db.execute("INSERT INTO grants VALUES('old-student-grant',NULL,900,9999999999,0)")


def old_contents(db):
    return {name:[tuple(r) for r in db.execute(sql)] for name,sql in {
      'activities':"SELECT * FROM activities WHERE id LIKE 'legacy-%' ORDER BY id",
      'questions':"SELECT * FROM questions WHERE activity_id LIKE 'legacy-%' ORDER BY activity_id",
      'settlements':"SELECT * FROM quiz_settlements WHERE activity_id LIKE 'legacy-%' ORDER BY activity_id",
      'groups':"SELECT * FROM activity_groups ORDER BY id",
      'memberships':"SELECT * FROM memberships ORDER BY id",
      'grants':"SELECT * FROM grants ORDER BY token",
    }.items()}


def seed_legacy_notes(db, *, expires=1, blocks=0):
    db.execute("INSERT INTO notes_sources VALUES('legacy-source',900,'legacy-sheet',7,'old worksheet')")
    db.execute("INSERT INTO notes_imports VALUES('legacy-import','legacy-source')")
    db.execute("INSERT INTO notes_catalogs VALUES('legacy-import',1,'{}','{}','old','old','old','2026-01-01T00:00:00Z')")
    db.execute("INSERT INTO notes_export_previews VALUES('legacy-preview','legacy-source','legacy-import',1,'legacy-0','old-result','{}','{}','old','old','old','2026-01-01T00:00:00Z','consumed')")
    db.execute("INSERT INTO notes_write_operations VALUES('legacy-operation','legacy-preview',900,'old-key','old-hash',NULL,'legacy-operation','recovering',?, 'SOURCE_WRITE_UNCERTAIN','2026-01-01T00:00:00Z','2026-01-01T00:00:00Z')",(blocks,))
    db.execute("INSERT INTO notes_write_items VALUES('legacy-operation','old-q','old-item','old-blank','unknown','SOURCE_WRITE_UNCERTAIN',NULL,'old-value')")
    db.execute("INSERT INTO notes_export_context VALUES('legacy-preview',NULL,'{}')")
    db.execute("INSERT INTO notes_source_leases VALUES('legacy-sheet',7,'legacy-operation','old-owner',?)",(expires,))


def old_notes_contents(db):
    return {table:[tuple(r) for r in db.execute('SELECT * FROM '+table+' ORDER BY 1')] for table in (
      'notes_sources','notes_imports','notes_catalogs','notes_export_previews','notes_write_operations',
      'notes_write_items','notes_export_context','notes_source_leases')}
