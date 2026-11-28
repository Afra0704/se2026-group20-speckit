from flask import current_app, request

from ..activities.membership import activity_scope
from ..activities.classroom_access import owned_classroom, requested_activity
from ..activities.classroom_membership import group_for, group_label
from ..auth import require_teacher
from ..db import connection, read_view
from ..http import ApiError
from .settlement import settled, status, try_pending
from .repository import activity_groups
import json


def teacher_submissions(db, activity_id, label):
    """Every accepted send, including resubmissions, in per-question order."""
    names = {row['id']: label(row['name']) for row in activity_groups(db, activity_id)}
    results = []
    for record in db.execute('SELECT content FROM questions WHERE activity_id=? ORDER BY position', (activity_id,)):
        question = json.loads(record['content'])
        entries = []
        for rank, row in enumerate(db.execute(
                'SELECT group_id,answers FROM quiz_submissions WHERE activity_id=? AND question_id=? ORDER BY accept_seq',
                (activity_id, question['question_id'])), 1):
            answers = json.loads(row['answers'])
            entries.append({'group_name': names[row['group_id']], 'rank': rank,
                            'items': [{'subitem_label': item['subitem_label'], 'answer_text': answers[item['item_id']]}
                                      for item in question['items']]})
        results.append({'question_id': question['question_id'], 'display_number': question['display_number'], 'groups': entries})
    return results


def results_for(activity_id):
    if closed_for_results(activity_id):
        # Settlement may write. Never run it inside the final authorized snapshot.
        try_pending(activity_id)
    return read_results(activity_id)


def result_scope(db, activity_id):
    if current_app.config["CLASSROOM_MODE"]:
        activity = requested_activity(db, activity_id)
        if request.headers.get("X-Activity-Role") == "teacher":
            owned_classroom(db, require_teacher(db), activity["classroom_id"])
            group = None
        else:
            group = group_for(db, activity["classroom_id"])
    else:
        activity, group = activity_scope(db, activity_id)
    return activity, group


@read_view
def closed_for_results(activity_id):
    activity, _ = result_scope(connection(), activity_id)
    return activity['phase'] == 'CLOSED'


@read_view
def read_results(activity_id):
    db = connection()
    activity, group = result_scope(db, activity_id)
    label = group_label if current_app.config["CLASSROOM_MODE"] else lambda name: name
    if activity["phase"] != "CLOSED":
        progress = current_app.config.get("GET_PROGRESS")
        rows = progress(db, activity_id) if group is None and activity["phase"] == "LIVE" and progress else []
        results = [{key: row[key] for key in ("question_id", "group_name", "submitted") if key in row}
                   for row in rows]
        for row in results:
            if "group_name" in row:
                row["group_name"] = label(row["group_name"])
        response = {"status": "active", "results": results}
        if group is None:
            response['submissions'] = teacher_submissions(db, activity_id, label)
        return response
    published = snapshot(db, activity_id)
    if published is None:
        if current_app.config.get("GET_SETTLED_RESULTS") is settled and status(db, activity_id) == "unavailable":
            return {"status": "unavailable"}
        return {"status": "pending"}
    response = {"status": "settled", "results": [project(row, group, label) for row in published["results"]]}
    if group is None:
        response['submissions'] = teacher_submissions(db, activity_id, label)
    return response


def snapshot(db, activity_id):
    read = current_app.config.get("GET_SETTLED_RESULTS")
    return read(db, activity_id) if read is not None else None


def project(row, group, label=lambda name: name):
    result = {"question_id": row["question_id"], "winner_name": label(row["winner_name"]),
              "winner_answer": row["winner_answer"]}
    entries = row["groups"]
    for key in ("display_number", "no_winner"):
        if key in row:
            result[key] = row[key]
    if "winner_items" in row:
        result["winner_items"] = public_items(row["winner_items"])
    if group is None:
        result["groups"] = [dict(project_entry(entry), group_name=label(entry["group_name"])) for entry in entries]
    else:
        own = next((entry for entry in entries if entry["group_id"] == group["id"]), None)
        result["own"] = project_entry(own) if own else None
    return result


def project_entry(entry):
    result = {key: entry[key] for key in ("answer", "rank")}
    if "items" in entry:
        result["items"] = public_items(entry["items"])
    return result


def public_items(items):
    return [{key: item[key] for key in ("item_id", "subitem_label", "answer_text")} for item in items]


def get_ended_snapshot(teacher_context, activity_id):
    db = connection()
    if current_app.config["CLASSROOM_MODE"]:
        if teacher_context != require_teacher(db):
            raise ApiError(403, "FORBIDDEN")
        activity = requested_activity(db, activity_id)
        owned_classroom(db, teacher_context, activity["classroom_id"])
    else:
        activity = db.execute("SELECT * FROM activities WHERE id = ?", (activity_id,)).fetchone()
        if (teacher_context != require_teacher(db) or activity is None
                or activity["teacher_id"] != teacher_context.teacher_id):
            raise ApiError(403, "FORBIDDEN")
    if activity["phase"] != "CLOSED":
        raise ApiError(409, "ACTIVITY_NOT_ENDED")
    try_pending(activity_id)
    data = snapshot(db, activity_id)
    if data is None:
        raise ApiError(409, "RESULT_NOT_READY")
    return data["snapshot"]
