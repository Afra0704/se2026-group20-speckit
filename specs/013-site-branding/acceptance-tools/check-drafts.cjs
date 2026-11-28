const fs=require('fs'),path=require('path'),os=require('os'),assert=require('assert/strict'),{spawn}=require('child_process');
const root=path.resolve(__dirname,'../../..'),base='http://127.0.0.1:5016',allowCache=process.env.DRAFT_BFCACHE==='1';
const data=JSON.parse(fs.readFileSync(path.join(root,'tmp/drafts-browser/data.json'),'utf8'));
const profile=fs.mkdtempSync(path.join(os.tmpdir(),'013-draft-chrome-'));
const args=['--headless=new','--disable-background-networking','--no-first-run','--remote-debugging-port=0',`--user-data-dir=${profile}`,'about:blank'];
if(!allowCache)args.unshift('--disable-features=BackForwardCache');
const child=spawn('C:/Program Files/Google/Chrome/Application/chrome.exe',args,{windowsHide:true,stdio:['ignore','ignore','pipe']});
(async()=>{let socket;try{
 const address=await new Promise((resolve,reject)=>{let log='';const timer=setTimeout(()=>reject(Error('Chrome startup timeout')),15000);child.stderr.on('data',s=>{log+=s;const match=log.match(/DevTools listening on (ws:\/\/[^\s]+)/);if(match){clearTimeout(timer);resolve(match[1]);}});child.on('error',reject);});
 socket=new WebSocket(address);await new Promise((r,j)=>{socket.onopen=r;socket.onerror=j;});let seq=0;const pending=new Map();
 socket.onmessage=({data})=>{const m=JSON.parse(data),p=pending.get(m.id);if(!p)return;pending.delete(m.id);clearTimeout(p.timer);m.error?p.reject(Error(m.error.message)):p.resolve(m.result);};
 const send=(method,params={},sessionId)=>new Promise((resolve,reject)=>{const id=++seq,timer=setTimeout(()=>reject(Error('Timeout '+method)),15000);pending.set(id,{resolve,reject,timer});socket.send(JSON.stringify({id,method,params,...(sessionId?{sessionId}:{})}));});
 const attach=async id=>{const {sessionId:sid}=await send('Target.attachToTarget',{targetId:id,flatten:true});await send('Page.enable',{},sid);return {id,sid};};
 const evaluate=async(p,expression)=>{const r=await send('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true,userGesture:true},p.sid);if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description||r.exceptionDetails.text);return r.result.value;};
 const wait=async(p,expression)=>{for(let i=0;i<100;i++){if(await evaluate(p,expression))return;await new Promise(r=>setTimeout(r,100));}throw Error('Wait failed '+expression+' / '+await evaluate(p,'document.body.innerText.slice(0,600)'));};
 const reload=async(p,condition)=>{await evaluate(p,`window.__qaReloadMarker=true`);await send('Page.reload',{},p.sid);await wait(p,`window.__qaReloadMarker!==true&&document.readyState==='complete'&&(${condition})`);};
 const {targetId}=await send('Target.createTarget',{url:base+'/student'});const p=await attach(targetId);
 const join=async(p,room)=>{await wait(p,`document.readyState==='complete'&&document.querySelector('#join')`);await evaluate(p,`(()=>{document.querySelector('[name="code"]').value=${JSON.stringify(room.code)};document.querySelector('[name="group_name"]').value='1';document.querySelector('#join').requestSubmit();})()`);await wait(p,`document.querySelectorAll('#questions form').length>=2`);};
 await join(p,data.rooms[0]);
 const values=()=>`[...document.querySelectorAll('#questions input')].map(i=>i.value)`;
 const fill=async(p,label)=>evaluate(p,`(()=>{document.querySelectorAll('#questions input').forEach((i,n)=>{i.value=${JSON.stringify(label)}+n;i.dispatchEvent(new Event('input',{bubbles:true}));});return ${values()};})()`);
 const original=await fill(p,' 草稿\n字串 ');
 await evaluate(p,`window.dispatchEvent(new Event('online'))`);await wait(p,`document.querySelector('#questions input')`);assert.deepEqual(await evaluate(p,values()),original);
 await reload(p,`document.querySelector('#questions input')`);assert.deepEqual(await evaluate(p,values()),original);
 await evaluate(p,`window.addEventListener('pageshow',e=>window.__qaCache=e.persisted)`);
 await evaluate(p,`document.querySelector('#student-home').click()`);await wait(p,`location.pathname==='/'&&document.readyState==='complete'`);
 let history=await send('Page.getNavigationHistory',{},p.sid);await send('Page.navigateToHistoryEntry',{entryId:history.entries[history.currentIndex-1].id},p.sid);
 await wait(p,`document.readyState==='complete'&&document.querySelector('#questions input')`);assert.deepEqual(await evaluate(p,values()),original);
 const cacheObserved=await evaluate(p,`window.__qaCache===true`);
 // Native window.open clones sessionStorage, exercising the copied-tab boundary.
 await evaluate(p,`window.open(location.href,'_blank');true`);
 let duplicate;
 for(let n=0;n<50&&!duplicate;n++){
  const targets=await send('Target.getTargets');duplicate=targets.targetInfos.find(t=>t.targetId!==p.id&&t.url.startsWith(base+'/student/classrooms/'));
  if(!duplicate)await new Promise(r=>setTimeout(r,100));
 }
 assert.ok(duplicate,'duplicate page exists');const copy=await attach(duplicate.targetId);await wait(copy,`document.querySelector('#questions input')`);
 assert.ok((await evaluate(copy,values())).every(s=>s===''));await send('Page.bringToFront',{},p.sid);await wait(p,`document.querySelector('#questions input')`);assert.deepEqual(await evaluate(p,values()),original);
 await send('Target.closeTarget',{targetId:copy.id});
 // A second classroom in the same tab must not consume the first draft.
 await send('Page.navigate',{url:base+'/student'},p.sid);await join(p,data.rooms[1]);
 assert.ok((await evaluate(p,values())).every(s=>s===''));await fill(p,'另一堂');
 await send('Page.navigate',{url:base+'/student/classrooms/'+data.rooms[0].id},p.sid);
 await wait(p,`location.pathname==='/student/classrooms/${data.rooms[0].id}'&&document.readyState==='complete'&&document.querySelector('#questions input')`);
 // Ordinary new navigation is not a legitimate return; it must not inherit old scope.
 assert.ok((await evaluate(p,values())).every(s=>s===''));
 await fill(p,'保留本堂');
 // Storage failure preserves memory and prevents the normal home link leaving.
 await evaluate(p,`(()=>{const set=Storage.prototype.setItem;window.__qaStorageRestore=()=>Storage.prototype.setItem=set;Storage.prototype.setItem=function(k,v){if(k.startsWith('student-view-draft:'))throw new DOMException('QA quota','QuotaExceededError');return set.call(this,k,v);};const i=document.querySelector('#questions input');i.value='不能遺失';i.dispatchEvent(new Event('input',{bubbles:true}));document.querySelector('#student-home').click();})()`);
 assert.equal(await evaluate(p,`location.pathname`),'/student/classrooms/'+data.rooms[0].id);
 assert.match(await evaluate(p,`document.querySelector('#draft-message').textContent`),/尚未可靠保存/);
 assert.equal(await evaluate(p,`document.querySelector('#questions input').value`),'不能遺失');
 await evaluate(p,`window.__qaStorageRestore();document.querySelector('#questions input').dispatchEvent(new Event('input',{bubbles:true}));`);
 // One pending question and one unsent draft survive the same-scope reload separately.
 await evaluate(p,`(()=>{const original=window.fetch;window.fetch=async function(...args){const response=await original.apply(this,args);const url=typeof args[0]==='string'?args[0]:args[0].url;if(url.includes('/submissions')&&response.status===201){window.fetch=original;throw new TypeError('QA response lost');}return response;};document.querySelector('#questions form').requestSubmit();})()`);
 await wait(p,`document.querySelector('#questions .submission-feedback').textContent.includes('結果未確認')`);
 const pendingBefore=await evaluate(p,`Object.keys(sessionStorage).filter(k=>k.startsWith('quiz-submission:')).map(k=>[k,sessionStorage.getItem(k)])`);
 const beforeReload=await evaluate(p,values());await reload(p,`document.querySelector('#questions input')?.readOnly===true`);
 assert.deepEqual(await evaluate(p,values()),beforeReload);
 assert.deepEqual(await evaluate(p,`Object.keys(sessionStorage).filter(k=>k.startsWith('quiz-submission:')).map(k=>[k,sessionStorage.getItem(k)])`),pendingBefore);
 await evaluate(p,`document.querySelector('#student-home').click()`);await wait(p,`location.pathname==='/'&&document.readyState==='complete'`);
 history=await send('Page.getNavigationHistory',{},p.sid);await send('Page.navigateToHistoryEntry',{entryId:history.entries[history.currentIndex-1].id},p.sid);await wait(p,`document.querySelector('#questions input')`);
 const returned=await evaluate(p,values());assert.equal(returned.at(-1),beforeReload.at(-1));
 assert.deepEqual(await evaluate(p,`Object.keys(sessionStorage).filter(k=>k.startsWith('quiz-submission:')).map(k=>[k,sessionStorage.getItem(k)])`),pendingBefore);
 // Only a fixture control calls the existing teacher close operation.
 await evaluate(p,`(async()=>{const r=await fetch('/_qa/close/${data.rooms[0].id}',{method:'POST',headers:{'X-CSRF-Token':document.querySelector('main').dataset.csrf}});if(!r.ok)throw Error('fixture close failed '+r.status+' '+await r.text());return true;})()`);await wait(p,`document.querySelector('#closed-notice').hidden===false`);
 assert.equal(await evaluate(p,`Object.keys(sessionStorage).filter(k=>k.startsWith('student-view-draft:')).some(k=>JSON.parse(sessionStorage.getItem(k)).context.room===${JSON.stringify(data.rooms[0].id)})`),false);
 assert.equal(await evaluate(p,`Object.keys(sessionStorage).filter(k=>k.startsWith('student-view-draft:')).some(k=>JSON.parse(sessionStorage.getItem(k)).context.room===${JSON.stringify(data.rooms[1].id)})`),true);
 await reload(p,`document.querySelector('#closed-notice').hidden===false`);
 const evidence={browser:(await send('Browser.getVersion')).product,cacheEnabled:allowCache,bfcacheActuallyObserved:cacheObserved,source:'real Flask templates / real tab APIs / temporary DB and synthetic Google/Sheets',cases:['online lifecycle','F5 unsent text','ordinary home/history back','copy isolation','two-room isolation','new navigation does not borrow old draft','storage failure blocks silent home','pending and draft coexist without moving key/body','home return keeps pending archived or continued','closed clears only its room, F5 terminal'],passed:true};
 const dir=path.join(root,'specs/013-site-branding/implementation-evidence');fs.mkdirSync(dir,{recursive:true});fs.writeFileSync(path.join(dir,`drafts-${allowCache?'cache-enabled':'cache-disabled'}.json`),JSON.stringify(evidence,null,2));console.log(JSON.stringify(evidence,null,2));
 }finally{socket?.close();child.kill();}})().catch(error=>{console.error(error);process.exitCode=1;child.kill();});
