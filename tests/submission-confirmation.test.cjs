const test=require('node:test');
const assert=require('node:assert/strict');
const vm=require('node:vm');
const fs=require('node:fs');
const source=fs.readFileSync('src/guided_notes/static/quiz-submission.js','utf8');
const event={preventDefault(){}};
function page({storage=new Map(),scope='original',values=[' 原答案A '],send=async()=>{throw new TypeError('response lost');}}={}){
 const fields=new Map(values.map((value,index)=>['i'+index,{input:{name:'i'+index,value,readOnly:false,addEventListener(){},setAttribute(){},removeAttribute(){}},notice:{}}]));
 const form={children:[],append(node){this.children.push(node);}},button={},requests=[];
 let next=0;
 const browser={crypto:{randomUUID:()=>`key-${++next}`},
  sessionStorage:{getItem:k=>storage.get(k),setItem:(k,v)=>storage.set(k,v),removeItem:k=>storage.delete(k)},
  document:{createElement:()=>({setAttribute(){}})},
  FormData:class{*[Symbol.iterator](){for(const [id,field] of fields)yield[id,field.input.value];}}};
 vm.runInNewContext(source,browser);
 const context={room:'r',activity:'a',group:1,operationScope:scope,live:true};
 const update=browser.QuizSubmission.attach(form,button,'q',()=>context,async(activity,body,key)=>{
  requests.push({activity,body:JSON.parse(JSON.stringify(body)),key});return send(requests.length);
 },undefined,undefined,fields);
 update();
 return {fields,form,button,requests,storage,context,update,retry:form.children.at(-1),feedback:form.children[0]};
}

test('sending and unknown keep every group item readable and readonly',async()=>{
 let reject;const p=page({values:[' A\n ','B'],send:()=>new Promise((_,r)=>reject=r)});
 const sending=p.form.onsubmit(event);
 for(const field of p.fields.values())assert.equal(field.input.readOnly,true);
 reject(new TypeError('response lost'));await sending;
 assert.match(p.feedback.textContent,/結果未確認/);
 assert.equal(p.retry.textContent,'確認送答結果');
 assert.equal(p.button.disabled,true);
 p.fields.get('i0').input.value='cannot replace pending';p.update();
 assert.equal(p.fields.get('i0').input.value,' A\n ');
 assert.equal(p.fields.get('i0').input.readOnly,true);
});

test('confirmed success unlocks fields and new edit gets a new key and current text',async()=>{
 const p=page({send:async n=>{if(n===1)throw new TypeError('lost');}});
 await p.form.onsubmit(event);await p.retry.onclick();
 assert.deepEqual(p.requests[1],p.requests[0]);
 assert.equal(p.fields.get('i0').input.readOnly,false);
 assert.equal(p.fields.get('i0').input.value,' 原答案A ');
 assert.equal(p.button.textContent,'重新提交');
 p.fields.get('i0').input.value='修改B';await p.form.onsubmit(event);
 assert.notEqual(p.requests[2].key,p.requests[1].key);
 assert.equal(p.requests[2].body.items[0].answer_text,'修改B');
});

test('same scope reload restores original payload without sending; copy cannot see it',async()=>{
 const first=page({values:['A',' B ']});await first.form.onsubmit(event);
 const reload=page({storage:first.storage,values:['','']});
 assert.equal(reload.requests.length,0);
 assert.deepEqual([...reload.fields.values()].map(f=>f.input.value),['A',' B ']);
 assert.ok([...reload.fields.values()].every(f=>f.input.readOnly));
 const copy=page({storage:first.storage,scope:'copy',values:['','']});
 assert.equal(copy.retry.hidden,true);
 assert.ok([...copy.fields.values()].every(f=>!f.input.readOnly&&f.input.value===''));
});

for(const [status,code] of [[400,'INVALID_ITEMS'],[429,'TOO_MANY_ATTEMPTS']])test(`first ${status} refusal unlocks editing`,async()=>{
 const p=page({send:async()=>{throw Object.assign(new Error(code),{status});}});
 await p.form.onsubmit(event);
 assert.equal(p.fields.get('i0').input.readOnly,false);
 assert.equal(p.retry.hidden,true);
 assert.equal(p.button.textContent,'提交');
});

for(const [status,code] of [[429,'TOO_MANY_ATTEMPTS'],[503,'UNAVAILABLE'],[409,'SUBMISSION_REPLAY_CONFLICT']])test(`unresolved ${status}/${code} keeps original visible and locked`,async()=>{
 const p=page({send:async n=>{if(n===1)throw new TypeError('lost');throw Object.assign(new Error(code),{status});}});
 await p.form.onsubmit(event);await p.retry.onclick();
 assert.deepEqual(p.requests[0],p.requests[1]);
 assert.equal(p.fields.get('i0').input.value,' 原答案A ');
 assert.equal(p.fields.get('i0').input.readOnly,true);
 assert.equal(p.button.disabled,true);
 assert.equal(p.retry.disabled,code==='SUBMISSION_REPLAY_CONFLICT');
});

test('unknown answer does not lock another question scope',async()=>{
 const p=page();await p.form.onsubmit(event);
 const other=page({storage:p.storage,scope:'other'});
 assert.equal(other.fields.get('i0').input.readOnly,false);
 assert.equal(other.button.disabled,false);
});
