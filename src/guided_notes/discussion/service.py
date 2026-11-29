import json
import hashlib
import hmac

from flask import current_app

from ..activities.classroom_access import owned_classroom, requested_activity, require_no_unfinished
from ..activities.classroom_membership import group_label
from ..activities.display_service import read_display
from ..auth import require_teacher
from ..http import ApiError, string
from ..quiz.results_gateway import snapshot


def state(db, classroom_id):
    row = db.execute('SELECT * FROM discussion_states WHERE classroom_id=?', (classroom_id,)).fetchone()
    return {'version': row['version'] if row else 0, 'visible': bool(row and row['visible']),
            'wall': json.loads(row['wall'])['public'] if row and row['visible'] else None}


def visible(db, classroom_id):
    row = db.execute('SELECT visible FROM discussion_states WHERE classroom_id=?', (classroom_id,)).fetchone()
    return bool(row and row['visible'])


def teacher_room(db, classroom_id, *, publishing=False):
    room = owned_classroom(db, require_teacher(db), classroom_id)
    if publishing:
        if room['state'] != 'OPEN':
            raise ApiError(409, 'CLASSROOM_CLOSED')
        require_no_unfinished(db, classroom_id)
    return room


def candidates(db, classroom_id, activity_id):
    teacher_room(db, classroom_id, publishing=True)
    activity = requested_activity(db, activity_id)
    if activity['classroom_id'] != classroom_id:
        raise ApiError(403, 'FORBIDDEN')
    if activity['phase'] != 'CLOSED':
        raise ApiError(409, 'ACTIVITY_NOT_ENDED')
    data = snapshot(db, activity_id)
    if data is None:
        raise ApiError(409, 'RESULT_NOT_READY')
    core = [json.loads(row['content']) for row in db.execute(
        'SELECT content FROM questions WHERE activity_id=? ORDER BY position', (activity_id,))]
    display = read_display(db, activity, core)
    if display is None:
        raise ApiError(409, 'DISPLAY_CONTENT_MISMATCH')
    try:
        version = state(db, classroom_id)['version']
        results = {row['question_id']:row for row in data['results']}
        questions = []
        for question, text in zip(core, display['questions'], strict=True):
            result = results[question['question_id']]
            groups = []
            for entry in result['groups']:
                answers = {item['item_id']:item['answer_text'] for item in entry['items']}
                groups.append({'group_id':entry['group_id'], 'group_name':group_label(entry['group_name']),
                               'items':[{'subitem_label':item['subitem_label'],
                                         'answer_text':answers[item['item_id']]} for item in question['items']]})
            # Stable anonymous preview order for this version; unrelated to rank.
            def anonymous_order(group):
                message = json.dumps([classroom_id,version,activity_id,question['question_id'],group['group_id']])
                key = current_app.secret_key
                return hmac.new(key.encode() if isinstance(key, str) else key,
                                message.encode(), hashlib.sha256).digest()
            groups.sort(key=anonymous_order)
            questions.append({'question_id':question['question_id'], 'display_number':question['display_number'],
                              'items':[{'subitem_label':i['subitem_label'],'prompt_text':i['prompt_text']} for i in text['items']],
                              'groups':groups})
        return {'version':version, 'activity_id':activity_id,
                'result_version':data['snapshot']['result_version'], 'questions':questions}
    except (KeyError, TypeError, ValueError):
        raise ApiError(409, 'RESULT_INVALID') from None


def check_version(db, classroom_id, body):
    expected = body.get('expected_version')
    if type(expected) is not int or expected < 0:
        raise ApiError(400, 'INVALID_REQUEST')
    current = state(db, classroom_id)
    if current['version'] != expected:
        raise ApiError(409, 'DISCUSSION_STALE')
    return expected


def save(db, classroom_id, version, wall):
    db.execute('''INSERT INTO discussion_states(classroom_id,version,visible,wall) VALUES (?,?,?,?)
                  ON CONFLICT(classroom_id) DO UPDATE SET version=excluded.version,
                  visible=excluded.visible,wall=excluded.wall''',
               (classroom_id, version+1, int(wall is not None), json.dumps(wall, ensure_ascii=False) if wall else None))
    db.execute('UPDATE classrooms SET state_version=state_version+1 WHERE id=?', (classroom_id,))
    return state(db, classroom_id)


def publish(db, classroom_id, body):
    teacher_room(db, classroom_id)
    version = check_version(db, classroom_id, body)
    data = candidates(db, classroom_id, string(body, 'activity_id'))
    qid = string(body, 'question_id')
    ids = body.get('group_ids')
    if (not isinstance(ids, list) or not ids or any(type(g) is not int for g in ids)
            or len(ids) != len(set(ids))):
        raise ApiError(400, 'DISCUSSION_SELECTION_INVALID')
    question = next((q for q in data['questions'] if q['question_id'] == qid), None)
    groups = {g['group_id']:g for g in question['groups']} if question else {}
    if any(g not in groups for g in ids):
        raise ApiError(400, 'DISCUSSION_SELECTION_INVALID')
    chosen = [g for g in question['groups'] if g['group_id'] in ids]
    cards = [{'label':f'答案 {label(index)}', 'answers':g['items']} for index, g in enumerate(chosen)]
    wall = {'activity_id':data['activity_id'], 'result_version':data['result_version'],
            'public':{'display_number':question['display_number'], 'items':question['items'], 'cards':cards}}
    return save(db, classroom_id, version, wall)


def label(index):
    result = ''
    while True:
        index, remainder = divmod(index, 26)
        result = chr(65+remainder)+result
        if not index:
            return result
        index -= 1


def close(db, classroom_id, body):
    teacher_room(db, classroom_id)
    version = check_version(db, classroom_id, body)
    return save(db, classroom_id, version, None)
