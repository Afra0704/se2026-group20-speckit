const test=require('node:test'),assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const file='src/guided_notes/static/student-view-drafts.js';
function load(map=new Map(),origin='doc-A',limit=512*1024,fail=false){
 const storage={getItem:k=>map.get(k),setItem:(k,v)=>{if(fail)throw Error('quota');map.set(k,v);},removeItem:k=>map.delete(k),get length(){return map.size;},key:i=>[...map.keys()][i]};
 const c={TextEncoder,Date,Map,Set,JSON,crypto:{randomUUID:()=>origin},sessionStorage:storage};
 vm.runInNewContext(fs.readFileSync(file,'utf8'),c);
 return {draft:c.StudentViewDrafts.create({storage,origin,limit}),map};
}
const context={room:'r',group:1,activity:'a',snapshot:'immutable-activity-and-items',scope:'scope-A'};
const fields=[{id:'i1',value:' 原文\n '},{id:'i2',value:'<b>字</b>'}];
const plain=x=>JSON.parse(JSON.stringify(x));

test('same document and verified reload preserve exact text, not credentials',()=>{
 const p=load();p.draft.capture({...context,page_token:'must-not-store'},fields);
 assert.deepEqual(plain(p.draft.restore(context,{verified:true,scopeContinued:true})),fields);
 const reload=load(p.map,'doc-B');
 assert.deepEqual(plain(reload.draft.restore(context,{verified:true,scopeContinued:true})),fields);
 assert.ok(![...p.map.values()].join('').includes('must-not-store'));
 assert.equal(reload.draft.restore(context,{verified:false,scopeContinued:true}),null);
});

test('copy cannot inherit; home back only forks unsent text after context verification',()=>{
 const p=load();p.draft.capture(context,fields);assert.equal(p.draft.markHome(context),true);
 p.draft.capture(context,fields); // pagehide must retain the explicit home intent.
 const copied=load(new Map(p.map),'doc-copy');
 assert.equal(copied.draft.restore({...context,scope:'copy'},{verified:true,navigation:'navigate'}),null);
 assert.equal(copied.draft.restore({...context,scope:'copy'},{verified:true,navigation:'back_forward'}),null);
 const back=load(p.map,'doc-back');
 assert.deepEqual(plain(back.draft.restore({...context,scope:'new'},{verified:true,navigation:'back_forward'})),fields);
 assert.ok([...p.map.keys()].every(k=>!k.startsWith('quiz-submission:')));
});

for(const change of [{room:'other'},{group:2},{activity:'new'},{snapshot:'new-version'}])test(`does not restore different ${Object.keys(change)[0]}`,()=>{
 const p=load();p.draft.capture(context,fields);p.draft.markHome(context);
 assert.equal(p.draft.restore({...context,...change},{verified:true,scopeContinued:true,navigation:'back_forward'}),null);
});

test('quota failure keeps memory and refuses silent navigation without truncating',()=>{
 const p=load(new Map(),'doc-A',80);assert.equal(p.draft.capture(context,fields),false);
 assert.equal(p.draft.canLeave(),false);
 assert.deepEqual(plain(p.draft.restore(context,{verified:true})),fields);
 const denied=load(new Map(),'doc-A',512*1024,true);
 assert.equal(denied.draft.capture(context,fields),false);assert.equal(denied.draft.canLeave(),false);
 assert.deepEqual(plain(denied.draft.restore(context,{verified:true})),fields);
});

test('clearing original scope never touches another room, copy, pending or grant',()=>{
 const p=load();p.draft.capture(context,fields);p.draft.capture({...context,room:'r2'},fields);
 p.map.set('quiz-submission:scope','original-operation');p.map.set('classroom-tab:r','grant');
 p.draft.clear(context);
 assert.equal(p.draft.restore(context,{verified:true,scopeContinued:true}),null);
 assert.deepEqual(plain(p.draft.restore({...context,room:'r2'},{verified:true})),fields);
 assert.equal(p.map.get('quiz-submission:scope'),'original-operation');assert.equal(p.map.get('classroom-tab:r'),'grant');
});
