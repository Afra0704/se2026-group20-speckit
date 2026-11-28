"""Teacher-only projection of one activity's originally settled results."""
import csv
from hashlib import sha256
from io import StringIO
import json
import re
import unicodedata

from flask import Response, current_app
from werkzeug.utils import secure_filename

from ..activities.classroom_access import owned_classroom, requested_activity
from ..activities.classroom_membership import group_label
from ..auth import require_teacher
from ..db import connection, read_view
from ..http import ApiError
from .settlement import status, try_pending


COLUMNS = (
    "課程名稱", "課堂名稱", "活動名稱", "活動識別", "結果版本", "題號", "題目識別",
    "小題標號", "小題識別", "組別", "答案", "搶答順位", "是否勝組", "作答狀態",
)
FORMULA_START = "=+-@＝＋－＠"
CONTROL = {"Cc", "Cf"}


def authorized_activity(db, activity_id):
    if not current_app.config["CLASSROOM_MODE"]:
        raise ApiError(404, "ACTIVITY_NOT_FOUND")
    teacher = require_teacher(db)
    activity = requested_activity(db, activity_id)
    room = owned_classroom(db, teacher, activity["classroom_id"])
    if activity["teacher_id"] != teacher.teacher_id:
        raise ApiError(404, "ACTIVITY_NOT_FOUND")
    if activity["phase"] != "CLOSED":
        raise ApiError(409, "ACTIVITY_NOT_ENDED")
    return activity, room


@read_view
def needs_recovery(activity_id):
    db = connection()
    authorized_activity(db, activity_id)
    return status(db, activity_id) == "pending"


@read_view
def read_export(activity_id):
    db = connection()
    activity, room = authorized_activity(db, activity_id)
    record = db.execute(
        "SELECT result_version, snapshot, results FROM quiz_settlements WHERE activity_id=?",
        (activity_id,),
    ).fetchone()
    if record is None:
        raise ApiError(409, "RESULT_UNAVAILABLE")
    version = record["result_version"]
    if version is None:
        raise ApiError(409, "RESULT_NOT_READY")
    course = db.execute("SELECT title FROM courses WHERE id=?", (room["course_id"],)).fetchone()
    try:
        snapshot = json.loads(record["snapshot"])
        results = json.loads(record["results"])
        questions = []
        for row in db.execute(
            "SELECT question_id, content FROM questions WHERE activity_id=? ORDER BY position",
            (activity_id,),
        ):
            question = json.loads(row["content"])
            if question["question_id"] != row["question_id"]:
                raise ValueError("question mismatch")
            questions.append(question)
        if (snapshot["activity_id"] != activity_id or snapshot["result_version"] != version
                or snapshot["ended"] is not True or snapshot["import_id"] != activity["import_id"]
                or snapshot["import_version"] != activity["import_version"]):
            raise ValueError("settlement mismatch")
        context = (course["title"], room["title"], activity["title"], activity_id, version)
        return encode_rows(context, questions, results, snapshot["units"])
    except (KeyError, TypeError, ValueError, OverflowError) as error:
        raise ApiError(422, "RESULT_INVALID") from error


def indexed(rows, key):
    if not isinstance(rows, list):
        raise ValueError("expected ordered records")
    by_id = {row[key]: row for row in rows}
    if len(by_id) != len(rows) or any(not isinstance(key, str) or not key for key in by_id):
        raise ValueError("invalid or duplicate identifiers")
    return by_id


def safe_cell(value):
    if isinstance(value, str) and value:
        for char in value:
            if unicodedata.category(char) not in CONTROL and not char.isspace():
                break
        if unicodedata.category(value[0]) in CONTROL or char in FORMULA_START:
            return "'" + value
    return value


def encode_rows(context, questions, results, units):
    ordered = indexed(questions, "question_id")
    by_question = indexed(results, "question_id")
    winners = indexed(units, "question_id")
    if not ordered or ordered.keys() != by_question.keys() or ordered.keys() != winners.keys():
        raise ValueError("question set mismatch")
    stream = StringIO(newline="")
    writer = csv.writer(stream, quoting=csv.QUOTE_ALL)
    writer.writerow(COLUMNS)
    for qid, question in ordered.items():
        result, unit = by_question[qid], winners[qid]
        items = indexed(question["items"], "item_id")
        groups = result["groups"]
        winner = unit["winner_group_id"]
        if (not items or not isinstance(groups, list)
                or question["display_number"] != result["display_number"]
                or result["no_winner"] is not (not groups) or unit["no_winner"] is not (not groups)):
            raise ValueError("invalid result")
        prefix = (*context, question["display_number"], qid)
        if groups:
            write_answers(writer, prefix, items, groups, winner, unit["answers"])
        else:
            if winner is not None or unit["answers"] != [] or result["winner_items"] != []:
                raise ValueError("unexpected winner")
            for item_id, item in items.items():
                write_row(writer, prefix, item, item_id, ("", "", "", "否", "無人作答"))
    return stream.getvalue().encode("utf-8-sig")


def write_answers(writer, prefix, items, groups, winner, winner_answers):
    if any(type(group["rank"]) is not int or type(group["group_id"]) is not int
           or not isinstance(group["group_name"], str) or not group["group_name"] for group in groups):
        raise ValueError("invalid group")
    ordered = sorted(groups, key=lambda group: group["rank"])
    if ([group["rank"] for group in ordered] != list(range(1, len(groups) + 1))
            or len({group["group_id"] for group in groups}) != len(groups)
            or winner != str(ordered[0]["group_id"])):
        raise ValueError("invalid ranks or winner")
    saved_winner = indexed(winner_answers, "item_id")
    winning_items = indexed(ordered[0]["items"], "item_id")
    if (saved_winner.keys() != items.keys() or winning_items.keys() != items.keys()
            or any(saved_winner[item_id]["answer_text"] != winning_items[item_id]["answer_text"]
                   or saved_winner[item_id]["blank_id"] != item["blank_id"]
                   for item_id, item in items.items())):
        raise ValueError("inconsistent winning answers")
    for group in ordered:
        answers = indexed(group["items"], "item_id")
        if items.keys() != answers.keys():
            raise ValueError("incomplete group answer")
        for item_id, item in items.items():
            answer = answers[item_id]
            if (not isinstance(answer["answer_text"], str) or
                    answer["subitem_label"] != item["subitem_label"]):
                raise ValueError("invalid answer")
            fields = (group_label(group["group_name"]), answer["answer_text"], group["rank"],
                      "是" if str(group["group_id"]) == winner else "否", "已作答")
            write_row(writer, prefix, item, item_id, fields)


def write_row(writer, prefix, item, item_id, fields):
    writer.writerow(safe_cell(value) for value in (*prefix, item["subitem_label"], item_id, *fields))


def filename(activity_id):
    if re.fullmatch(r"[A-Za-z0-9_-]{1,80}", activity_id):
        return f"results-{activity_id}.csv"
    suffix = sha256(activity_id.encode()).hexdigest()[:16]
    label = secure_filename(activity_id)[:50].strip("._-") or "activity"
    return f"results-{label}-{suffix}.csv"


def download(activity_id):
    if needs_recovery(activity_id):
        try_pending(activity_id)
    response = Response(read_export(activity_id), content_type="text/csv; charset=utf-8")
    response.headers.set("Content-Disposition", "attachment", filename=filename(activity_id))
    response.headers["Cache-Control"] = "no-store"
    return response
