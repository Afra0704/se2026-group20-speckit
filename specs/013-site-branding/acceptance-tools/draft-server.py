"""TESTING-only real-page draft fixture, synthetic identity and Sheets, temporary DB."""
import json, logging, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
RUN=ROOT/'tmp/drafts-browser'
RUN.mkdir(parents=True,exist_ok=True)
sys.path[:0]=[str(ROOT/'src'),str(ROOT/'tests'),str(ROOT/'tests/integration')]
from google_support import google_app,google_teacher,post
from test_classroom_notes_integration import prepare_real_course
app=google_app.__wrapped__(Path(tempfile.mkdtemp(prefix='013-draft-')))
assert app.testing
@app.post('/_qa/close/<room_id>')
def close(room_id):
    response=post(teacher,f'/teacher/classrooms/{room_id}/close',confirm=True)
    return response.json or {},response.status_code
teacher=google_teacher.__wrapped__(app)
cid,catalog,room=prepare_real_course(app,teacher)
second=post(teacher,f'/teacher/courses/{cid}/classrooms',title='另一堂').json
for value in [room,second]:
    path=f"/teacher/classrooms/{value['classroom_id']}/activities"
    aid=post(teacher,path,import_id=catalog['import_id'],import_version=1,title='草稿返回測試').json['activity_id']
    assert post(teacher,f'{path}/{aid}/start').status_code==200
(RUN/'data.json').write_text(json.dumps({'rooms':[{'code':v['code'],'id':v['classroom_id']} for v in [room,second]]}),encoding='utf-8')
logging.getLogger('werkzeug').setLevel(logging.ERROR)
print('013 draft TESTING fixture on 5016; temporary DB, fake Google and recorded Sheets only.',flush=True)
app.run(host='127.0.0.1',port=5016,debug=False,use_reloader=False)
