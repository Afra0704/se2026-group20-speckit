(() => {
  function render(panel, wall) {
    if (!panel) return;
    panel.replaceChildren();
    if (!wall) { panel.hidden = true; return; }
    panel.hidden = false;
    const heading = document.createElement('h2');
    heading.textContent = `匿名答案講評 · 題目 ${wall.display_number}`;
    panel.append(heading);
    for (const item of wall.items) {
      const prompt = document.createElement('p');
      prompt.className = 'question-prompt';
      prompt.textContent = [item.subitem_label, item.prompt_text].filter(Boolean).join(' ');
      panel.append(prompt);
    }
    const grid = document.createElement('div');
    grid.className = 'discussion-grid';
    for (const card of wall.cards) {
      const section = document.createElement('section');
      section.className = 'discussion-card';
      const label = document.createElement('h3'); label.textContent = card.label;
      section.append(label);
      for (const item of card.answers) {
        const answer = document.createElement('p');
        answer.className = 'discussion-answer';
        answer.textContent = [item.subitem_label, item.answer_text].filter(v => v != null).join(' ');
        section.append(answer);
      }
      grid.append(section);
    }
    panel.append(grid);
  }

  // Version controls content order; a fresh authorized state renews the lease.
  function create(panel, onExpire, {schedule = setTimeout, cancel = clearTimeout} = {}) {
    let version = -1, timer = null;
    return {
      update(data) {
        if (!data || !Number.isInteger(data.version) || data.version < version) return false;
        if (timer !== null) cancel(timer);
        timer = schedule(() => { timer = null; render(panel, null); onExpire?.(); }, 5000);
        if (data.version !== version) {
          version = data.version;
          render(panel, data.visible ? data.wall : null);
        }
        return true;
      },
      clear() {
        if (timer !== null) cancel(timer);
        timer = null; version = -1; render(panel, null);
      },
    };
  }
  function label(index) {
    let result = '';
    do { result = String.fromCharCode(65+index%26)+result; index = Math.floor(index/26)-1; } while(index >= 0);
    return `答案 ${result}`;
  }
  globalThis.DiscussionWall = {render, create, label};
})();
