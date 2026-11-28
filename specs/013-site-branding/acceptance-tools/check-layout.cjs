const fs=require('fs'),{spawn}=require('child_process'),assert=require('assert/strict');
const path=require('path'),os=require('os');
const root=path.resolve(__dirname,'../../..');
const run=process.env.BRANDING_QA_DIR||path.join(root,'tmp/branding-layout');
const observations=[];
const profile=fs.mkdtempSync(path.join(os.tmpdir(),'013-branding-browser-'));
const child=spawn(process.env.BRANDING_CHROME||'C:/Program Files/Google/Chrome/Application/chrome.exe',['--headless=new','--no-first-run','--no-default-browser-check','--disable-background-networking','--disable-extensions','--disable-sync','--remote-debugging-port=0',`--user-data-dir=${profile}`,'about:blank'],{windowsHide:true,stdio:['ignore','ignore','pipe']});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
(async()=>{
 let socket;
 try{
 const address=await new Promise((resolve,reject)=>{let log='';const t=setTimeout(()=>reject(Error('startup timeout')),15000);child.stderr.on('data',v=>{log+=v;const m=log.match(/DevTools listening on (ws:\/\/[^\s]+)/);if(m){clearTimeout(t);resolve(m[1]);}});child.on('error',reject);});
 socket=new WebSocket(address);await new Promise((r,j)=>{socket.onopen=r;socket.onerror=j;});let seq=0;const pending=new Map();
 socket.onmessage=({data})=>{const m=JSON.parse(data);if(!m.id)return;const p=pending.get(m.id);if(!p)return;pending.delete(m.id);clearTimeout(p.t);m.error?p.reject(Error(m.error.message)):p.resolve(m.result);};
 const send=(method,params={},sessionId)=>new Promise((resolve,reject)=>{let id=++seq;const t=setTimeout(()=>reject(Error('timeout '+method)),15000);pending.set(id,{resolve,reject,t});socket.send(JSON.stringify({id,method,params,...(sessionId?{sessionId}:{})}));});
 const evaluate=async(p,expression)=>{const r=await send('Runtime.evaluate',{expression,awaitPromise:true,returnByValue:true,userGesture:true},p.sid);if(r.exceptionDetails)throw Error(r.exceptionDetails.exception?.description||r.exceptionDetails.text);return r.result.value;};
 const wait=async(p,expr)=>{for(let n=0;n<60;n++){if(await evaluate(p,expr))return;await sleep(150);}throw Error('wait failed '+expr+' / '+await evaluate(p,`JSON.stringify({url:location.pathname,ready:document.readyState,hidden:document.hidden,text:document.body.innerText.slice(0,700)})`));};
 const attach=async id=>{const {sessionId:sid}=await send('Target.attachToTarget',{targetId:id,flatten:true});await send('Page.enable',{},sid);return{id,sid};};
 const base='http://127.0.0.1:5015';
 const pages=JSON.parse(fs.readFileSync(path.join(run,'pages.json'),'utf8'));
 const dir=path.join(root,'specs/013-site-branding/implementation-evidence');fs.mkdirSync(dir,{recursive:true});
 for(const authenticated of [false,true]){
  const {browserContextId}=await send('Target.createBrowserContext');
  const {targetId}=await send('Target.createTarget',{url:'about:blank',browserContextId});const p=await attach(targetId);
  if(authenticated){await send('Page.navigate',{url:base+'/_qa/login'},p.sid);await wait(p,`location.pathname==='/teacher/workspace'&&document.readyState==='complete'`);}
  const names=authenticated?Object.keys(pages).filter(k=>!['home','login','join','student'].includes(k)):['home','login','join','student'];
  for(const name of names)for(const width of [320,390,768,1366]){
   await send('Emulation.setDeviceMetricsOverride',{width,height:900,deviceScaleFactor:1,mobile:false},p.sid);
   if(name==='student'&&width===320){
    await send('Page.navigate',{url:base+'/student'},p.sid);await wait(p,`document.querySelector('#join')&&document.readyState==='complete'`);
    const code=JSON.parse(fs.readFileSync(path.join(run,'student-code.json'),'utf8')).code;
    await evaluate(p,`(()=>{document.querySelector('[name="code"]').value=${JSON.stringify(code)};document.querySelector('[name="group_name"]').value='2';document.querySelector('#join').requestSubmit();})()`);
    await wait(p,`location.pathname===${JSON.stringify(pages.student)}&&document.querySelector('#questions input')`);
   }
   if(name==='error'){await send('Network.enable',{},p.sid);await send('Network.setExtraHTTPHeaders',{headers:{Accept:'text/html'}},p.sid);}
   await send('Page.navigate',{url:base+pages[name]},p.sid);
   await wait(p,`location.pathname===${JSON.stringify(pages[name].split('?')[0])}&&document.readyState==='complete'`);
   if(name==='student')await wait(p,`document.querySelector('#questions input')`);
   if(name==='classroom'){
    await wait(p,`[...document.querySelectorAll('#activities button')].some(b=>b.textContent==='查看 版面核對活動 結果')`);
    await evaluate(p,`[...document.querySelectorAll('#activities button')].find(b=>b.textContent==='查看 版面核對活動 結果').click()`);
    await wait(p,`document.querySelector('#results table')`);
   }
   if(name==='error'){await evaluate(p,`(async()=>{const response=await fetch(location.href,{headers:{Accept:'text/html'}});if(!response.headers.get('content-type').includes('text/html'))throw Error('HTML error representation unavailable');const html=await response.text();document.open();document.write(html);document.close();return true;})()`);await wait(p,`document.readyState==='complete'`);}
   await evaluate(p,`document.fonts.ready.then(()=>true)`);await sleep(120);
   const dims=await evaluate(p,`(()=>{const d=document.documentElement;return {width:innerWidth,clientWidth:d.clientWidth,pageWidth:d.scrollWidth,title:document.title,mains:document.querySelectorAll('main').length,tables:[...document.querySelectorAll('table')].map(t=>({wrapped:!!t.closest('.table-scroll,.scroll'),width:t.scrollWidth})),hiddenErrors:[...document.querySelectorAll('[hidden]')].filter(e=>getComputedStyle(e).display!=='none').length}})()`);
   assert.ok(dims.title.includes('超級有料的搶答系統'),JSON.stringify({name,...dims,body:await evaluate(p,`document.body.innerText.slice(0,400)`),contentType:await evaluate(p,`document.contentType`)}));assert.equal(dims.mains,1,name);assert.equal(dims.hiddenErrors,0,name);
   if(dims.pageWidth>dims.clientWidth+1){
    const offenders=await evaluate(p,`[...document.querySelectorAll('body *')].filter(e=>!e.closest('.table-scroll,.scroll')&&e.getBoundingClientRect().right>document.documentElement.clientWidth+1).slice(0,8).map(e=>({tag:e.tagName,id:e.id,cls:e.className,w:e.getBoundingClientRect().width}))`);
    throw Error(JSON.stringify({name,...dims,offenders}));
   }
   assert.ok(dims.tables.every(t=>t.wrapped),name+' unwrapped table');
   let screenshot=null;
   if((['home','login','export','student'].includes(name)&&width===390)||(name==='lectures'&&width===1366)){
    screenshot=name+'-'+width+'.png';const image=await send('Page.captureScreenshot',{format:'png'},p.sid);fs.writeFileSync(dir+'/'+screenshot,Buffer.from(image.data,'base64'));
   }
   observations.push({page:name,...(name==='error'?{representation:'real HTML error response explicitly fetched with Accept:text/html'}:{}),...dims,...(screenshot?{screenshot}:{})});
  }
  if(!authenticated){
   await send('Page.navigate',{url:base+pages.student},p.sid);await wait(p,`document.querySelector('#questions input')`);
   const inline=await evaluate(p,`(()=>{const f=document.querySelector('#questions form');const inputs=[...f.querySelectorAll('input')];inputs.forEach(i=>i.value=' ');f.requestSubmit();return {invalid:inputs.every(i=>i.getAttribute('aria-invalid')==='true'),focus:document.activeElement===inputs[0],notice:inputs.every(i=>{const n=document.getElementById(i.getAttribute('aria-describedby'));return n&&!n.hidden&&getComputedStyle(n).display!=='none'&&n.textContent==='答案不可為空';}),button:f.querySelector('button').textContent,global:document.querySelector('#message').textContent};})()`);
   assert.deepEqual(inline,{invalid:true,focus:true,notice:true,button:'提交',global:''});
   observations.push({feedback:'blank input has visible local errors and focus; never accepted or resubmit',passed:true});
   await evaluate(p,`(()=>{const f=document.querySelector('#questions form');f.querySelectorAll('input').forEach((i,n)=>{i.value=' 原文 '+n+' ';i.dispatchEvent(new Event('input',{bubbles:true}));});f.requestSubmit();})()`);
   await wait(p,`document.querySelector('#questions .submission-feedback').textContent==='答案已受理'`);
   assert.equal(await evaluate(p,`document.querySelector('#message').textContent`),'');
   assert.equal(await evaluate(p,`document.querySelector('#questions form button').textContent`),'重新提交');
   observations.push({feedback:'accepted response remains in its question and enables resubmit',passed:true});
   await send('Page.navigate',{url:base+'/'},p.sid);await wait(p,`location.pathname==='/'&&document.readyState==='complete'`);
   const tabTargets=[];
   for(let n=0;n<3;n++){
    await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Tab',code:'Tab',windowsVirtualKeyCode:9},p.sid);
    await send('Input.dispatchKeyEvent',{type:'keyUp',key:'Tab',code:'Tab',windowsVirtualKeyCode:9},p.sid);
    tabTargets.push(await evaluate(p,`({href:document.activeElement.getAttribute('href'),outline:getComputedStyle(document.activeElement).outlineStyle})`));
   }
   assert.deepEqual(tabTargets.map(t=>t.href),['/','/teacher','/student']);assert.ok(tabTargets.every(t=>t.outline==='solid'));
   await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:'\r',unmodifiedText:'\r'},p.sid);
   await send('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13},p.sid);
   await wait(p,`location.pathname==='/student'&&document.readyState==='complete'`);
   observations.push({keyboard:'home brand / teacher / student Tab order, visible focus, Enter joins entry',passed:true});
  }
  if(authenticated){await send('Page.navigate',{url:base+'/teacher/notes'},p.sid);await wait(p,`location.pathname==='/teacher/notes'&&document.readyState==='complete'`);await send('Page.bringToFront',{},p.sid);const toggled=await evaluate(p,`(()=>{const summary=document.querySelector('details[data-identity] summary');summary.focus();return !!summary;})()`);assert.ok(toggled);await send('Input.dispatchKeyEvent',{type:'keyDown',key:'Enter',code:'Enter',windowsVirtualKeyCode:13,text:'\r',unmodifiedText:'\r'},p.sid);await send('Input.dispatchKeyEvent',{type:'keyUp',key:'Enter',code:'Enter',windowsVirtualKeyCode:13},p.sid);await wait(p,`document.querySelector('details[data-identity]').open===true`);observations.push({keyboard:'teacher identity disclosure opens with Enter; forms retained',passed:true});}
  await send('Target.disposeBrowserContext',{browserContextId});
 }
 const result={browser:(await send('Browser.getVersion')).product,source:'controlled real Flask templates / synthetic Google and Sheets / temporary DB',observations};
 fs.writeFileSync(dir+'/layout-check.json',JSON.stringify(result,null,2));
 console.log(JSON.stringify({browser:result.browser,layout_cases:observations.filter(v=>v.page).length,keyboard_cases:2,feedback_cases:observations.filter(v=>v.feedback).length,passed:true},null,2));
 }finally{socket?.close();child.kill();}
})().catch(e=>{console.error(e);process.exitCode=1;child.kill();});
