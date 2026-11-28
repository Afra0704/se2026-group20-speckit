"""Controlled fixture only: real app and SQLite, synthetic Google/Sheets."""
import json, logging, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
RUN=ROOT/'tmp/confirmation-browser'
RUN.mkdir(parents=True,exist_ok=True)
sys.path[:0]=[str(ROOT/'src'),str(ROOT/'tests'),str(ROOT/'tests/integration')]
from google_support import google_app, google_teacher, post
from test_classroom_notes_integration import prepare_real_course
from guided_notes.db import connection
app=google_app.__wrapped__(Path(tempfile.mkdtemp(prefix='014-confirm-')))
assert app.testing
@app.get('/_qa/accepted')
def accepted():
    rows=connection().execute('SELECT operation_id,answers FROM quiz_submissions WHERE activity_id=? ORDER BY accept_seq',(aid,)).fetchall()
    return {'submissions':[{'key':r['operation_id'],'answers':json.loads(r['answers'])} for r in rows]}
teacher=google_teacher.__wrapped__(app)
cid,catalog,room=prepare_real_course(app,teacher)
path=f"/teacher/classrooms/{room['classroom_id']}/activities"
aid=post(teacher,path,import_id=catalog['import_id'],import_version=1,title='014確認流程').json['activity_id']
assert post(teacher,f'{path}/{aid}/start').status_code==200
(RUN/'data.json').write_text(json.dumps({'code':room['code'],'room':room['classroom_id']}),encoding='utf-8')
logging.getLogger('werkzeug').setLevel(logging.ERROR)
print('Controlled 014 temporary DB, synthetic Google/Sheets; no real cloud or credentials.',flush=True)
app.run(host='127.0.0.1',port=5014,debug=False,use_reloader=False)
