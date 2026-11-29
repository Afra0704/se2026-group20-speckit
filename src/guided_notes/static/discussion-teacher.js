(() => {
  const messages = {
    DISCUSSION_STALE: '講評已在其他頁面更新，請讀取最新狀態後重新挑選。',
    DISCUSSION_SELECTION_INVALID: '請選擇這一題至少一份有效答案。',
    ACTIVITY_IN_PROGRESS: '請先結束目前活動並等待結算，再開始匿名講評。',
    CLASSROOM_CLOSED: '課堂已結束，無法公開講評。',
    RESULT_NOT_READY: '結果尚未結算完成，請稍後再試。',
    DISPLAY_CONTENT_MISMATCH: '這場活動缺少完整題目，無法公開講評。',
  };

  function create(panel, {api, getRoom, notify}) {
    let epoch = 0, current = null, draft = null, busy = false;
    const base = () => `/teacher/classrooms/${encodeURIComponent(getRoom())}/discussion`;
    const currentRoom = room => room && room === getRoom();
    function reset() { epoch++; current = null; draft = null; busy = false; panel?.replaceChildren(); }
    async function sync() {
      const room = getRoom(), request = epoch;
      if (!room) return;
      const data = await api(base());
      if (!currentRoom(room) || request !== epoch || data.version < (current?.version ?? -1)) return;
      const changed = data.version !== current?.version;
      current = data;
      if (changed) {
        if (draft && data.version !== draft.version) {
          draft = null;
          notify('講評狀態已更新，請重新挑選要公開的答案。');
        }
        draw();
      }
    }
    function draw() {
      if (!panel || !current) return;
      panel.replaceChildren();
      const heading = document.createElement('h2'); heading.textContent = '匿名答案講評牆';
      const status = document.createElement('p');
      status.textContent = current.visible ? '學生目前正在觀看匿名講評。' : '目前未向學生顯示講評。';
      const close = document.createElement('button');
      close.type = 'button'; close.textContent = '關閉講評'; close.disabled = busy || !current.visible;
      close.onclick = () => write('/close', {expected_version:current.version});
      panel.append(heading, status, close);
      if (current.visible) {
        const live = document.createElement('div');
        DiscussionWall.render(live, current.wall); panel.append(live);
      }
      if (draft) drawDraft();
    }
    function drawDraft() {
      const data = draft;
      const hint = document.createElement('p');
      hint.textContent = '下方來源組別僅老師可見。請檢查答案文字是否自含組名；學生只會看到匿名卡片。勾選與預覽不會自動公開。';
      const select = document.createElement('select');
      select.setAttribute('aria-label', '選擇講評題目');
      for (const q of data.questions) {
        const option = document.createElement('option'); option.value = q.question_id;
        option.textContent = `題目 ${q.display_number}`; select.append(option);
      }
      const choices = document.createElement('div'), preview = document.createElement('div');
      const publish = document.createElement('button');
      publish.type = 'button'; publish.textContent = '顯示到學生畫面'; publish.disabled = true;
      let question = null, inputs = [];
      function updatePreview() {
        const picked = inputs.filter(pair => pair.input.checked).map(pair => pair.group);
        publish.disabled = busy || !picked.length;
        DiscussionWall.render(preview, picked.length ? {display_number:question.display_number, items:question.items,
          cards:picked.map((g, index) => ({label:DiscussionWall.label(index), answers:g.items}))} : null);
        // Candidate order is fixed anonymously for the expected version.
      }
      function choose() {
        question = data.questions.find(q => q.question_id === select.value) || data.questions[0];
        choices.replaceChildren(); inputs = [];
        if (!question) { publish.disabled = true; return; }
        for (const group of question.groups) {
          const label = document.createElement('label'); label.className = 'discussion-choice';
          const input = document.createElement('input'); input.type = 'checkbox';
          input.onchange = updatePreview;
          const text = document.createElement('span');
          text.textContent = `${group.group_name}：${group.items.map(i => [i.subitem_label,i.answer_text].filter(v => v != null).join(' ')).join('；')}`;
          label.append(input, text); choices.append(label); inputs.push({input, group});
        }
        if (!question.groups.length) {
          const empty = document.createElement('p'); empty.textContent = '這題尚無有效答案，無法公開。'; choices.append(empty);
        }
        updatePreview();
      }
      select.onchange = choose;
      publish.onclick = () => write('', {expected_version:data.version, activity_id:data.activity_id,
        question_id:question.question_id, group_ids:inputs.filter(p => p.input.checked).map(p => p.group.group_id)});
      panel.append(hint, select, choices, preview, publish); choose();
    }
    async function write(suffix, body) {
      if (busy) return;
      const room = getRoom(), request = ++epoch;
      busy = true;
      for (const control of panel.querySelectorAll('button, input, select')) control.disabled = true;
      try {
        const data = await api(base()+suffix, body);
        if (!currentRoom(room) || request !== epoch) return;
        if (data.version < (current?.version ?? -1)) {
          draft = null;
          notify('講評已有較新的更新，請以目前顯示的狀態為準。');
          return;
        }
        current = data; draft = null;
        notify(data.visible ? '匿名講評已顯示到學生畫面。' : '匿名講評已關閉。');
      } catch (error) {
        if (!currentRoom(room) || request !== epoch) return;
        draft = null;
        notify(messages[error.message] || '操作結果尚未確認，正在讀取最新講評狀態；不會自動重送。');
        try {
          const latest = await api(base());
          if (currentRoom(room) && request === epoch && latest.version >= (current?.version ?? -1)) current = latest;
        } catch { if (currentRoom(room) && request === epoch) current = null; }
      } finally {
        if (currentRoom(room) && request === epoch) {
          busy = false;
          if (current) draw();
          else {
            panel.replaceChildren();
            const retry = document.createElement('button'); retry.type = 'button'; retry.textContent = '重新讀取講評狀態';
            retry.onclick = () => sync().catch(() => notify('讀取失敗，請確認連線後重試。')); panel.append(retry);
          }
        }
      }
    }
    async function pick(activityId) {
      const room = getRoom();
      if (!room || busy) return;
      const request = ++epoch;
      try {
        const data = await api(base()+`/candidates?activity_id=${encodeURIComponent(activityId)}`);
        if (!currentRoom(room) || request !== epoch) return;
        // Load state again so a concurrent publication never becomes a silent overwrite.
        const latest = await api(base());
        if (!currentRoom(room) || request !== epoch) return;
        if (latest.version < (current?.version ?? -1)) {
          draft = null; draw(); notify(messages.DISCUSSION_STALE); return;
        }
        current = latest;
        if (data.version !== latest.version) {
          draft = null; notify(messages.DISCUSSION_STALE);
        } else draft = data;
        draw(); panel.scrollIntoView?.({behavior:'smooth', block:'start'});
      } catch (error) {
        if (currentRoom(room) && request === epoch) notify(messages[error.message] || '無法讀取講評候選，請稍後重試。');
      }
    }
    return {reset, sync, pick};
  }
  globalThis.DiscussionTeacher = {create};
})();
