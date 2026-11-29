CREATE TABLE IF NOT EXISTS discussion_states (
    classroom_id TEXT PRIMARY KEY REFERENCES classrooms(id),
    version INTEGER NOT NULL CHECK(version >= 0),
    visible INTEGER NOT NULL CHECK(visible IN (0,1)),
    wall TEXT,
    CHECK ((visible=1 AND wall IS NOT NULL) OR (visible=0 AND wall IS NULL))
);
CREATE TRIGGER IF NOT EXISTS discussion_classroom_retract
AFTER UPDATE OF current_activity_id,state ON classrooms
WHEN NEW.current_activity_id IS NOT OLD.current_activity_id OR NEW.state != OLD.state
BEGIN
    UPDATE discussion_states SET visible=0,wall=NULL,version=version+1 WHERE classroom_id=NEW.id;
END;
CREATE TRIGGER IF NOT EXISTS discussion_activity_retract
AFTER UPDATE OF phase ON activities
WHEN NEW.phase IN ('PREPARING','LIVE') AND NEW.phase != OLD.phase
BEGIN
    UPDATE discussion_states SET visible=0,wall=NULL,version=version+1
    WHERE classroom_id IN (SELECT classroom_id FROM classroom_activities WHERE activity_id=NEW.id);
END;
