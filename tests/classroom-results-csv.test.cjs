const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');

test('CSV action ignores repeat clicks and stale responses, validates and releases successful downloads', async () => {
  const requests = [], clicked = [], released = [];
  const panel = {children: [], append(...nodes) { this.children.push(...nodes); }};
  let current = true;
  const context = vm.createContext({
    document: {
      querySelector: () => ({dataset: {role: 'student'}}),
      getElementById: () => null,
      addEventListener() {},
      createElement: () => ({click() { clicked.push(this.download); }}),
    },
    localStorage: {getItem: () => null},
    window: {addEventListener() {}},
    setInterval() {},
    setTimeout: fn => fn(),
    fetch: path => new Promise(resolve => requests.push({path, resolve})),
    URL: {createObjectURL: () => 'blob:test', revokeObjectURL: address => released.push(address)},
    panel, isCurrent: () => current,
  });
  vm.runInContext(fs.readFileSync('src/guided_notes/static/classroom.js', 'utf8'), context);
  vm.runInContext('addCsvDownload(panel, "original", isCurrent)', context);
  const [button, feedback] = panel.children;
  const csvResponse = {
    ok: true, headers: {get: name => name === 'Content-Type' ? 'text/csv; charset=utf-8' :
      'attachment; filename=results-original.csv'}, blob: async () => ({}),
  };
  const old = button.onclick();
  await button.onclick();
  assert.equal(requests.length, 1);
  assert.equal(requests[0].path, '/activities/original/results.csv');
  current = false;
  requests[0].resolve(csvResponse);
  await old;
  assert.deepEqual(clicked, []);

  current = true;
  const wrongFormat = button.onclick();
  requests[1].resolve({...csvResponse, headers: {get: () => 'application/json'}});
  await wrongFormat;
  assert.match(feedback.textContent, /格式不符/);
  assert.deepEqual(clicked, []);
  const retry = button.onclick();
  requests[2].resolve(csvResponse);
  await retry;
  assert.deepEqual(clicked, ['results-original.csv']);
  assert.deepEqual(released, ['blob:test']);
});
