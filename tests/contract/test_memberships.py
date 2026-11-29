from conftest import post
from formal_support import control,state


def test_membership_and_browser_recovery(app,teacher,activity):
    first,second,outsider=(app.test_client() for _ in range(3))
    aid=activity['activity_id'];rid=activity['classroom_id'];code=activity['code']
    assert post(first,'/classroom-memberships',code=code,group_name=' ').status_code==400
    a=post(first,'/classroom-memberships',code=code,group_name='1').json
    b=post(second,'/classroom-memberships',code=code,group_name='1').json
    assert a['group_id']==b['group_id']
    assert len(state(first,aid).json['activity']['questions'])==3
    assert control(first,aid,'start').status_code==401
    assert control(teacher,aid,'start').status_code==200
    assert control(teacher,aid,'finish').status_code==200
    # Activity end keeps the classroom joinable, per the current confirmed rule.
    assert post(outsider,'/classroom-memberships',code=code,group_name='2').status_code==201
    first.delete_cookie('session')
    assert state(first,aid).status_code==401
    assert post(first,f'/classrooms/{rid}/result-access').status_code==204
    assert state(first,aid).json['activity']['group_name']=='第 1 組'
    assert post(first,f'/activities/{aid}/submissions',question_id='q1',items=[]).status_code==409
