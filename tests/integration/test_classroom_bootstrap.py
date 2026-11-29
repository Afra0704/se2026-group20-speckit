import sqlite3
from pathlib import Path

import pytest

from guided_notes import create_app


def test_classroom_bootstrap_is_separate_and_idempotent(app, tmp_path):
    original = app.config["DATABASE"]
    with sqlite3.connect(original) as db:
        before=db.execute('SELECT * FROM teachers ORDER BY id').fetchall()
    create_app({"TESTING":True,"TEACHER_AUTH_MODE":"test_password","SECRET_KEY":"test-only","CLASSROOM_MODE":False,"DATABASE":original})
    with sqlite3.connect(original) as db:
        assert db.execute('SELECT * FROM teachers ORDER BY id').fetchall()==before
    config = {"TESTING": True, "TEACHER_AUTH_MODE": "test_password", "SECRET_KEY": "test-only", "CLASSROOM_MODE": True,
              "DATABASE": str(tmp_path / "separate.sqlite3")}
    create_app(config)
    with sqlite3.connect(config["DATABASE"]) as db:
        db.execute("INSERT INTO teachers(username,password_hash) VALUES ('saved','fixture')")
    create_app(config)
    with sqlite3.connect(config["DATABASE"]) as db:
        assert db.execute("SELECT username FROM teachers").fetchone() == ("saved",)
