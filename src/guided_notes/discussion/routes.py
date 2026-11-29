from flask import Blueprint, request

from ..db import connection, read_view, write_transaction
from ..http import payload, string
from . import service

discussion = Blueprint('discussion', __name__)


@discussion.get('/teacher/classrooms/<classroom_id>/discussion')
@read_view
def status(classroom_id):
    service.teacher_room(connection(), classroom_id)
    return service.state(connection(), classroom_id)


@discussion.get('/teacher/classrooms/<classroom_id>/discussion/candidates')
@read_view
def candidates(classroom_id):
    return service.candidates(connection(), classroom_id, string(request.args, 'activity_id'))


@discussion.post('/teacher/classrooms/<classroom_id>/discussion')
def publish(classroom_id):
    body = payload()
    with write_transaction() as db:
        return service.publish(db, classroom_id, body)


@discussion.post('/teacher/classrooms/<classroom_id>/discussion/close')
def close(classroom_id):
    body = payload()
    with write_transaction() as db:
        return service.close(db, classroom_id, body)
