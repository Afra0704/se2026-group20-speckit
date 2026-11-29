const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

class Element {
  constructor(tag = 'div') { this.tag = tag; this.children = []; this.hidden = false; this.textContent = ''; this.value = ''; }
  append(...items) { this.children.push(...items); }
  replaceChildren(...items) { this.children = items; this.textContent = ''; }
  setAttribute() {}
  querySelectorAll(selector) {
    const tags = selector.split(',').map(s => s.trim());
    return this.children.flatMap(c => typeof c === 'string' ? [] : [...(tags.includes(c.tag) ? [c] : []), ...c.querySelectorAll(selector)]);
  }
}
const text = panel => panel.textContent + panel.children.map(c => typeof c === 'string' ? c : text(c)).join(' ');
const wall = answer => ({display_number:'3',items:[{subitem_label:null,prompt_text:'討論題目'}],
  cards:[{label:'答案 A',answers:[{subitem_label:null,answer_text:answer}]}]});
function runtime() {
  const timers = new Map(); let next = 0;
  const context = vm.createContext({document:{createElement:tag => new Element(tag)},
    setTimeout:fn => { timers.set(++next, fn); return next; }, clearTimeout:id => timers.delete(id)});
  for (const name of ['discussion-wall.js','discussion-teacher.js']) {
    vm.runInContext(fs.readFileSync(`src/guided_notes/static/${name}`, 'utf8'), context);
  }
  return {context, timers};
}

test('wall rejects stale versions, clears on close and expires even when requests never resolve', () => {
  const {context,timers} = runtime(), panel = new Element(); let expired = 0;
  const view = context.DiscussionWall.create(panel, () => expired++);
  assert.equal(view.update({version:2,visible:true,wall:wall('<script>純文字</script>')}), true);
  assert.match(text(panel), /<script>純文字<\/script>/);
  assert.equal(panel.querySelectorAll('script').length, 0);
  assert.equal(view.update({version:1,visible:true,wall:wall('old')}), false);
  assert.doesNotMatch(text(panel), /old/);
  assert.equal(view.update({version:3,visible:false,wall:null}), true);
  assert.equal(panel.hidden, true);
  view.update({version:4,visible:true,wall:wall('new')});
  [...timers.values()][0]();
  assert.equal(panel.hidden, true); assert.equal(expired,1);
  view.clear();
  assert.equal(view.update({version:0,visible:true,wall:wall('new classroom')}), true);
  assert.match(text(panel), /new classroom/);
});

test('same-version authorized state renews lease and labels handle more than 26 answers', () => {
  const {context,timers} = runtime(), panel = new Element();
  const view = context.DiscussionWall.create(panel);
  view.update({version:1,visible:true,wall:wall('one')});
  const first = [...timers.keys()][0];
  view.update({version:1,visible:true,wall:wall('ignored mutation')});
  assert.equal(timers.has(first), false); assert.equal(timers.size,1);
  assert.match(text(panel),/one/); assert.doesNotMatch(text(panel),/mutation/);
  assert.equal(context.DiscussionWall.label(0),'答案 A');
  assert.equal(context.DiscussionWall.label(26),'答案 AA');
});

test('teacher draft stays private, previews exact anonymous cards and publishes only checked groups', async () => {
  const {context} = runtime(), panel = new Element(), calls = [], notices = [];
  let status = {version:0,visible:false,wall:null};
  const candidates = {version:0,activity_id:'a',questions:[{question_id:'q',display_number:'3',items:wall('').items,
    groups:[{group_id:2,group_name:'第 2 組',items:[{answer_text:'<img>文字'}]},
            {group_id:1,group_name:'第 1 組',items:[{answer_text:'另一答案'}]}]}]};
  const control = context.DiscussionTeacher.create(panel, {getRoom:()=> 'r',notify:message => notices.push(message),
    api:async(path,body) => {
      calls.push({path,body});
      if (path.includes('candidates')) return candidates;
      if (body) status = {version:1,visible:true,wall:wall('<img>文字')};
      return status;
    }});
  await control.pick('a');
  const [first,second] = panel.querySelectorAll('input');
  first.checked = true; first.onchange();
  assert.equal(calls.filter(c => c.body).length,0);
  const publish = panel.querySelectorAll('button').find(b => b.textContent === '顯示到學生畫面');
  assert.equal(publish.disabled,false);
  await publish.onclick();
  const body = calls.find(c => c.body).body;
  assert.deepEqual(JSON.parse(JSON.stringify(body)),{expected_version:0,activity_id:'a',question_id:'q',group_ids:[2]});
  assert.match(text(panel),/學生目前正在觀看匿名講評/);
  assert.doesNotMatch(text(panel),/第 2 組/);
  assert.equal(second.checked,undefined);
});

test('late candidates cannot cross rooms and a stale publication refreshes without automatically retrying', async () => {
  const {context} = runtime(), panel = new Element(); let room = 'r', release, posts=0;
  const candidates = new Promise(resolve => { release = resolve; });
  const control = context.DiscussionTeacher.create(panel,{getRoom:()=>room,notify:()=>{},api:async(path,body)=>{
    if(path.includes('candidates'))return candidates;
    if(body){posts++;throw new Error('DISCUSSION_STALE');}
    return {version:2,visible:true,wall:wall('latest')};
  }});
  const pending=control.pick('a'); room='other';control.reset();
  release({version:0,questions:[]});await pending;
  assert.equal(panel.children.length,0);
  await control.sync();
  await panel.querySelectorAll('button').find(b=>b.textContent==='關閉講評').onclick();
  assert.equal(posts,1);
  assert.match(text(panel),/latest/);
});

test('late teacher publication reply never replaces a newer synchronized close', async () => {
  const {context}=runtime(),panel=new Element(),notices=[];
  let status={version:0,visible:false,wall:null},release;
  const pending=new Promise(resolve=>{release=resolve;});
  const control=context.DiscussionTeacher.create(panel,{getRoom:()=> 'r',notify:m=>notices.push(m),
    api:async(path,body)=>{
      if(body)return pending;
      if(path.includes('candidates'))return {version:0,activity_id:'a',questions:[{question_id:'q',display_number:'3',
        items:wall('').items,groups:[{group_id:1,group_name:'第 1 組',items:[{answer_text:'answer'}]}]}]};
      return status;
    }});
  await control.pick('a');
  const input=panel.querySelectorAll('input')[0];input.checked=true;input.onchange();
  const publishing=panel.querySelectorAll('button').find(b=>b.textContent==='顯示到學生畫面').onclick();
  status={version:2,visible:false,wall:null};
  await control.sync();
  release({version:1,visible:true,wall:wall('stale publication')});await publishing;
  assert.match(text(panel),/目前未向學生顯示講評/);
  assert.doesNotMatch(text(panel),/stale publication/);
  assert.equal(panel.querySelectorAll('button').find(b=>b.textContent==='關閉講評').disabled,true);
});

async function studentRuntime() {
  const ids=Object.fromEntries(['room-content','discussion-wall','questions','results','state','message',
    'closed-notice','access-notice','activity-title','recover'].map(id=>[id,new Element()]));
  const main=new Element();main.dataset={classroomId:'room',csrf:'fixture'};
  const intervals=[],timeouts=new Map(),results=[];let seq=0,hang=false;
  let state={classroom_id:'room',classroom_state:'OPEN',state_version:1,group_name:'第 1 組',
    activity:{activity_id:'a',phase:'CLOSED',title:'Quiz',group_id:1,questions:[]},
    discussion:{version:0,visible:false,wall:null}};
  const context=vm.createContext({AbortController,
    document:{hidden:false,querySelector:()=>main,getElementById:id=>ids[id],createElement:tag=>new Element(tag),addEventListener(){}},
    window:{addEventListener(){}},setInterval:fn=>intervals.push(fn),
    setTimeout:fn=>{timeouts.set(++seq,fn);return seq;},clearTimeout:id=>timeouts.delete(id),
    fetch:async path=>{
      if(path.endsWith('/state')){
        if(hang)return new Promise(()=>{});
        return {ok:true,json:async()=>JSON.parse(JSON.stringify(state))};
      }
      if(path.startsWith('/activities/'))return new Promise(resolve=>results.push(payload=>resolve({ok:true,json:async()=>payload})));
      return {ok:true,json:async()=>({activities:[{activity_id:'a',title:'Quiz'}]})};
    }});
  for(const name of ['discussion-wall.js','student-room.js'])vm.runInContext(fs.readFileSync(`src/guided_notes/static/${name}`,'utf8'),context);
  const flush=async()=>{await new Promise(setImmediate);await new Promise(setImmediate);};
  await flush();
  return {ids,results,timeouts,flush,setState:next=>{state={...state,...next};},hang:()=>{hang=true;},
    tick:async()=>{intervals[0]();await flush();}};
}

test('student clears named result, rejects its late reply, restores results after close and clears on hung state lease', async()=>{
  const x=await studentRuntime();
  assert.equal(x.results.length,1);
  x.setState({state_version:2,discussion:{version:1,visible:true,wall:wall('匿名內容')}});
  await x.tick();
  assert.equal(x.ids.results.hidden,true);
  assert.equal(x.ids.state.textContent,'匿名講評中');
  assert.match(text(x.ids['discussion-wall']),/匿名內容/);
  x.results[0]({status:'settled',results:[{display_number:'3',winner_name:'第 2 組',winner_answer:'secret'}]});
  await x.flush();assert.doesNotMatch(text(x.ids.results),/secret|第 2 組/);
  x.setState({state_version:3,discussion:{version:2,visible:false,wall:null}});
  await x.tick();
  assert.equal(x.ids['discussion-wall'].hidden,true);
  assert.equal(x.ids.results.hidden,false);
  assert.equal(x.results.length,2);
  x.results[1]({status:'settled',results:[{display_number:'3',winner_name:'第 2 組',winner_answer:'normal'}]});
  await x.flush();assert.match(text(x.ids.results),/normal/);
  x.hang();await x.tick();
  [...x.timeouts.values()].at(-1)();
  assert.equal(x.ids['room-content'].hidden,true);
  assert.doesNotMatch(text(x.ids.results),/normal/);
});
