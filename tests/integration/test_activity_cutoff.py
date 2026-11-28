from formal_support import create_activity, control, state, results
import sqlite3
from concurrent.futures import ThreadPoolExecutor
from threading import Event
from contextlib import contextmanager

import pytest

from conftest import post
from guided_notes.activities import classroom_access, classroom_routes
from guided_notes.db import connection
from guided_notes.http import ApiError
from guided_notes.quiz import submission_gateway
from quiz_support import published_quiz, submit_question


@pytest.mark.parametrize("submit_first", [True, False])
def test_formal_cutoff_orders_commit_at_the_shared_lock(app, teacher, monkeypatch, submit_first):
    activity, questions = published_quiz(app, teacher)
    student = app.test_client()
    assert post(student, "/classroom-memberships", code=activity["code"], group_name="1").status_code == 201
    aid = activity["activity_id"]
    url = f"/activities/{aid}"
    assert control(teacher, (url).rsplit('/', 1)[-1], 'start').status_code == 200
    locked, contender, release = Event(), Event(), Event()
    owner, other = (submission_gateway, classroom_access) if submit_first else (classroom_access, submission_gateway)
    owner_transaction, other_transaction = owner.write_transaction, other.write_transaction

    @contextmanager
    def hold_owner():
        with owner_transaction() as db:
            if not locked.is_set():
                locked.set()
                assert release.wait(5)
            yield db

    @contextmanager
    def track_other():
        contender.set()
        with other_transaction() as db:
            yield db

    monkeypatch.setattr(owner, "write_transaction", hold_owner)
    monkeypatch.setattr(other, "write_transaction", track_other)
    with ThreadPoolExecutor(2) as pool:
        invoke = [(submit_question, student, aid, questions[0]), (control, teacher, aid, "finish")]
        if not submit_first:
            invoke.reverse()
        first = pool.submit(*invoke[0])
        try:
            assert locked.wait(5)
            second = pool.submit(*invoke[1])
            assert contender.wait(5)
        finally:
            release.set()
        assert [first.result().status_code, second.result().status_code] == (
            [201, 200] if submit_first else [200, 409])
    row = results(teacher, (url).rsplit('/', 1)[-1]).json["results"][0]
    assert row["no_winner"] is (not submit_first)


def fixture_storage(app):
    with app.app_context():
        connection().execute("CREATE TABLE accepted (answer TEXT NOT NULL)")


def test_cutoff_both_orders(app, teacher, activity, joined):
    student = joined[0]
    url = f"/activities/{activity['activity_id']}"
    body = dict(question_id="q1", items=[{"item_id": "i1-1", "answer_text": "  answer\n"}])
    fixture_storage(app)
    assert post(student, url + "/submissions", **body).status_code == 409
    assert control(teacher, (url).rsplit('/', 1)[-1], 'start').status_code == 200
    inside, release = Event(), Event()

    def accept(db, context, answers):
        db.execute("INSERT INTO accepted VALUES (?)", (answers["i1-1"],))
        inside.set()
        assert release.wait(2)

    app.config["ACCEPT_SUBMISSION"] = accept
    blank = dict(question_id="q1", items=[{"item_id": "i1-1", "answer_text": " \n\t"}])
    assert post(student, url + "/submissions", **blank).status_code == 400
    with ThreadPoolExecutor(2) as pool:
        submission = pool.submit(post, student, url + "/submissions", **body)
        assert inside.wait(2)
        closing = pool.submit(control, teacher, activity["activity_id"], "finish")
        release.set()
        assert submission.result().status_code == 201
        assert closing.result().status_code == 200
    assert post(student, url + "/submissions", **body).status_code == 409
    assert post(app.test_client(), "/classroom-memberships", code=activity["code"], group_name="3").status_code == 201
    with sqlite3.connect(app.config["DATABASE"]) as db:
        assert db.execute("SELECT answer FROM accepted").fetchall() == [("  answer\n",)]


def test_rejected_submission_rolls_back(app, teacher, activity, joined):
    url = f"/activities/{activity['activity_id']}"
    fixture_storage(app)
    control(teacher, (url).rsplit('/', 1)[-1], 'start')

    def accept(db, context, answers):
        db.execute("INSERT INTO accepted VALUES ('partial')")
        raise ApiError(409, "REJECTED")

    app.config["ACCEPT_SUBMISSION"] = accept
    body = dict(question_id="q1", items=[{"item_id": "i1-1", "answer_text": "answer"}])
    assert post(joined[0], url + "/submissions", **body).status_code == 409
    with app.app_context():
        assert connection().execute("SELECT count(*) FROM accepted").fetchone()[0] == 0


def test_join_cannot_slip_past_closing_transaction(app, teacher, activity, monkeypatch):
    url = f"/activities/{activity['activity_id']}"
    assert control(teacher, (url).rsplit('/', 1)[-1], 'start').status_code == 200
    original = classroom_routes.transition
    updated, release = Event(), Event()

    def hold_close(*args):
        result = original(*args)
        updated.set()
        assert release.wait(2)
        return result

    monkeypatch.setattr(classroom_routes, "transition", hold_close)
    outsider = app.test_client()
    with ThreadPoolExecutor(2) as pool:
        closing = pool.submit(post,teacher,f"/teacher/classrooms/{activity['classroom_id']}/close",confirm=True)
        assert updated.wait(2)
        joining = pool.submit(post, outsider, "/classroom-memberships", code=activity["code"], group_name="3")
        release.set()
        assert closing.result().status_code == 200
        assert joining.result().status_code in (403,404,409)
    with app.app_context():
        assert connection().execute("SELECT count(*) FROM classroom_memberships").fetchone()[0] == 0
