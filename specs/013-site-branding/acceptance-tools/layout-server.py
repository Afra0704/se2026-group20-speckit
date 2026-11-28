"""Controlled real-HTML fixture for 013 layout checks, never a production entrypoint."""
import json, logging, os, sys, tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
RUN=Path(os.environ.get('BRANDING_QA_DIR',str(ROOT/'tmp/branding-layout')))
RUN.mkdir(parents=True,exist_ok=True)
sys.path[:0]=[str(ROOT/'src'),str(ROOT/'tests'),str(ROOT/'tests/integration')]
from google_support import google_app, google_teacher, post
from test_classroom_notes_integration import prepare_real_course
from flask import redirect
from guided_notes.db import connection
qa=Path(tempfile.mkdtemp(prefix='013-layout-'))
app=google_app.__wrapped__(qa)
assert app.testing
teacher=None
@app.get('/_qa/login')
def qa_login():
    response=redirect('/teacher/workspace')
    cookie=teacher.get_cookie(app.config['SESSION_COOKIE_NAME'])
    response.set_cookie(cookie.key,cookie.value,httponly=True,samesite='Lax')
    return response
teacher=google_teacher.__wrapped__(app)
cid,catalog,room=prepare_real_course(app,teacher)
with app.app_context():
    connection().execute('UPDATE courses SET title=? WHERE id=?',('軟體工程與跨領域專題實務：長課程名稱 / '+ 'LongCourseName'*6,cid))
student=app.test_client()
group=post(student,'/classroom-memberships',code=room['code'],group_name='1').json
endpoint=f"/teacher/classrooms/{room['classroom_id']}/activities"
aid=post(teacher,endpoint,import_id=catalog['import_id'],import_version=1,title='版面核對活動').json['activity_id']
assert post(teacher,f'{endpoint}/{aid}/start').status_code==200
from uuid import uuid4
for question in catalog['questions']:
    submitted=student.post(f'/activities/{aid}/submissions',json={'question_id':question['question_id'],
        'items':[{'item_id':item['item_id'],'answer_text':'QA-'+('LongAnswerWithoutSpaces'*10)} for item in question['items']]},
        headers={'X-CSRF-Token':student.get('/csrf').json['csrf'],'Idempotency-Key':str(uuid4())})
    assert submitted.status_code==201,submitted.text
assert post(teacher,f'{endpoint}/{aid}/finish').status_code==200
snapshot={'contract_version':1,'activity_id':aid,'import_id':catalog['import_id'],'import_version':1,'result_version':'synthetic-layout','ended':True,'units':[{'question_id':q['question_id'],'winner_group_id':str(group['group_id']),'no_winner':False,'answers':[{'item_id':i['item_id'],'blank_id':i['blank_id'],'answer_text':'QA-'+('LongAnswerWithoutSpaces'*10)} for i in q['items']]} for q in catalog['questions']]}
app.config['GET_SETTLED_RESULTS']=lambda db,value: {'snapshot':snapshot,'results':[]} if value==aid else None
preview=post(teacher,'/teacher/notes/export-previews',activity_id=aid)
assert preview.status_code==201,preview.text
pid=preview.json['preview_id']
pages={'home':'/','login':'/teacher/login?error=access_denied','join':'/student','welcome':'/teacher','courses':'/teacher/workspace','overview':f'/teacher/workspace/courses/{cid}','lectures':f'/teacher/workspace/courses/{cid}/lectures','classrooms':f'/teacher/workspace/courses/{cid}/classrooms','classroom':f'/teacher/workspace/courses/{cid}/classrooms/{room["classroom_id"]}','notes':'/teacher/notes','export':f'/teacher/notes/export-previews/{pid}','error':'/teacher/notes/operations/missing'}
live=post(teacher,endpoint,import_id=catalog['import_id'],import_version=1,title='送答提示整合檢查').json['activity_id']
assert post(teacher,f'{endpoint}/{live}/start').status_code==200
pages['student']=f'/student/classrooms/{room["classroom_id"]}'
(RUN/'student-code.json').write_text(json.dumps({'code':room['code']}),encoding='utf-8')
(RUN/'pages.json').write_text(json.dumps(pages),encoding='utf-8')
logging.getLogger('werkzeug').setLevel(logging.ERROR)
print('Controlled temporary DB / fake Google / recorded Sheets; no real credentials or cloud writes.',flush=True)
app.run(host='127.0.0.1',port=5015,debug=False,use_reloader=False)
