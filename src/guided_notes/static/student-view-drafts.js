/* Presentation-only drafts. Never store credentials or transfer pending operations. */
globalThis.StudentViewDrafts = (() => {
  const prefix = 'student-view-draft:v1:';
  function create(options = {}) {
    let storage;
    try { storage = options.storage ?? globalThis.sessionStorage; } catch {}
    const origin = options.origin ?? globalThis.crypto?.randomUUID?.() ?? `${Date.now()}-${Math.random()}`;
    const limit = options.limit ?? 512 * 1024;
    const memory = new Map();
    const unsaved = new Set();
    const valid = c => c && ['room','activity','snapshot','scope'].every(k => typeof c[k] === 'string' && c[k]) && c.group != null;
    const key = c => prefix + JSON.stringify([c.room,c.scope]);
    const identity = c => [c.room,String(c.group),c.activity,c.snapshot];
    const same = (a,b) => JSON.stringify(identity(a)) === JSON.stringify(identity(b));
    function get(k) {
      if (memory.has(k)) return memory.get(k);
      try {
        const record = JSON.parse(storage?.getItem(k) ?? 'null');
        return record?.schema === 1 && valid(record.context) && Array.isArray(record.items) &&
          record.items.every(item=>typeof item?.id==='string' && typeof item.value==='string') ? record : null;
      } catch { return null; }
    }
    function keys() {
      const result = new Set(memory.keys());
      try { for (let i=0;i<storage.length;i++) { const k=storage.key(i); if(k?.startsWith(prefix))result.add(k); } } catch {}
      return [...result];
    }
    function remove(k) { memory.delete(k); unsaved.delete(k); try { storage?.removeItem(k); } catch {} }
    function put(record) {
      const k=key(record.context);
      memory.set(k,record);
      const hasText=record.items.some(item => item.value.length > 0);
      try {
        let bytes=0;
        for(const candidate of keys()) {
          const value=get(candidate);
          if(value)bytes+=new TextEncoder().encode(JSON.stringify(value)).byteLength;
        }
        if(bytes>limit || !storage)throw new Error('Draft storage unavailable');
        storage.setItem(k,JSON.stringify(record));
        unsaved.delete(k);
      } catch { if(hasText)unsaved.add(k);else unsaved.delete(k); }
      return unsaved.size===0;
    }
    function capture(context, fields) {
      if(!valid(context))return true;
      // Whitelist both context and item data; the caller's tokens never serialize.
      const savedContext={room:context.room,group:context.group,activity:context.activity,snapshot:context.snapshot,scope:context.scope};
      const items=fields.filter(item => typeof item.id==='string' && typeof item.value==='string').map(item => ({id:item.id,value:item.value}));
      const previous=get(key(context));
      const home=previous?.origin===origin && previous.home===true && same(previous.context,context);
      return put({schema:1,context:savedContext,items,origin,saved_at:Date.now(),home});
    }
    function restore(context, evidence={}) {
      if(!valid(context)||evidence.verified!==true)return null;
      const record=get(key(context));
      if(record && same(record.context,context) &&
          (record.origin===origin || evidence.scopeContinued===true)) {
        return record.items.map(item=>({...item}));
      }
      const candidates=keys().map(k=>[k,get(k)]).filter(([,r])=>r && r.home && same(r.context,context));
      if(evidence.navigation!=='back_forward') {
        // A copied/new document must not later reuse a copied home's intent.
        for(const [,r] of candidates) { r.home=false; put(r); }
        return null;
      }
      if(candidates.length!==1)return null;
      const [oldKey,old]=candidates[0];
      const result=old.items.map(item=>({...item}));
      const saved=capture(context,result);
      if(saved && oldKey!==key(context))remove(oldKey);
      return result;
    }
    function markHome(context) {
      if(!valid(context))return true;
      const record=get(key(context));
      if(!record)return true;
      return put({...record,home:true});
    }
    function clear(context) {
      if(context?.room && context?.scope)remove(key(context));
    }
    function clearRoom(room) {
      for(const k of keys())if(get(k)?.context.room===room)remove(k);
    }
    return {capture,restore,markHome,clear,clearRoom,canLeave:()=>unsaved.size===0};
  }
  return {create};
})();
