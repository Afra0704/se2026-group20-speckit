const test = require("node:test");
const assert = require("node:assert/strict");
const vm = require("node:vm");
const fs = require("node:fs");

test("a copied operation scope cannot retry or clear the original document's pending answer", async () => {
  const storage = new Map();
  const sent = [];
  const browser = {
    crypto: {randomUUID: () => "original-key"},
    sessionStorage: {getItem: k => storage.get(k), setItem: (k, v) => storage.set(k, v),
      removeItem: k => storage.delete(k), get length() { return storage.size; },
      key: i => [...storage.keys()][i]},
    document: {createElement: () => ({})},
    FormData: class { *[Symbol.iterator]() { yield ["i", "original answer"]; } },
  };
  vm.runInNewContext(fs.readFileSync("src/guided_notes/static/quiz-submission.js", "utf8"), browser);
  const quiz = browser.QuizSubmission;
  function attach(operationScope) {
    const form = {append(node) { this.retry = node; }};
    const button = {};
    const update = quiz.attach(form, button, "q", () => ({room: "r", activity: "a", group: 1, operationScope}),
      async (activity, body, key) => {
        sent.push({activity, body, key});
        if (sent.length === 1) throw new Error("unknown outcome");
      }, () => {}, () => {});
    update();
    return {form, button};
  }
  const original = attach("original");
  await original.form.onsubmit({preventDefault() {}});
  assert.equal(original.button.disabled, true);
  assert.equal(quiz.hasPending("r", "original"), true);
  const copy = attach("copy");
  assert.equal(copy.form.retry.hidden, true);
  quiz.clearScope("r", "copy");
  assert.equal(sent.length, 1);
  await attach("original").form.retry.onclick();
  assert.deepEqual(sent[1], sent[0]);
  assert.equal(storage.size, 0);
});

test("same-tab reload restores an unresolved operation without auto-sending", async () => {
  const storage = new Map();
  const sent = [];
  let group = 1;
  let next = 0;
  function load() {
    const browser = {
      crypto: {randomUUID: () => String(++next)},
      sessionStorage: {getItem: k => storage.get(k), setItem: (k, v) => storage.set(k, v),
        removeItem: k => storage.delete(k)},
      document: {createElement: () => ({})},
      FormData: class { *[Symbol.iterator]() { yield ["i", " 原答案 "]; } },
    };
    vm.runInNewContext(fs.readFileSync("src/guided_notes/static/quiz-submission.js", "utf8"), browser);
    const form = {append(node) { this.retry = node; }};
    const button = {};
    const update = browser.QuizSubmission.attach(form, button, "q", () => ({activity: "a", group}),
      async (activity, body, key) => {
        sent.push({activity, body, key});
        if (sent.length === 1) throw new Error("offline");
      }, () => {}, () => {});
    update();
    return form;
  }
  const original = load();
  await original.onsubmit({preventDefault() {}});
  assert.equal(sent.length, 1);
  group = 2;
  assert.equal(load().retry.hidden, true);
  group = 1;
  const reloaded = load();
  assert.equal(reloaded.retry.hidden, false);
  assert.equal(sent.length, 1);
  await reloaded.retry.onclick();
  assert.deepEqual(JSON.stringify(sent[1]), JSON.stringify(sent[0]));
  assert.equal(storage.size, 0);
  await reloaded.onsubmit({preventDefault() {}});
  assert.notEqual(sent[2].key, sent[1].key);
});

for (const oldStatus of [201, 409]) {
  test(`late ${oldStatus} from a replaced form preserves the newer operation for retry`, async () => {
    const storage = new Map();
    const sent = [];
    let next = 0;
    const browser = {
      crypto: {randomUUID: () => String(++next)},
      sessionStorage: {getItem: k => storage.get(k), setItem: (k, v) => storage.set(k, v),
        removeItem: k => storage.delete(k)},
      document: {createElement: () => ({})},
      FormData: class {
        constructor(form) { this.answer = form.answer; }
        *[Symbol.iterator]() { yield ["i", this.answer]; }
      },
    };
    vm.runInNewContext(fs.readFileSync("src/guided_notes/static/quiz-submission.js", "utf8"), browser);

    function attach(answer) {
      const form = {answer, append(node) { this.retry = node; }};
      browser.QuizSubmission.attach(form, {}, "q", () => ({room: "r", activity: "a", group: 1}),
        (activity, body, key) => new Promise((resolve, reject) => sent.push({activity, body, key, resolve, reject})),
        () => {}, () => {});
      return form;
    }

    const event = {preventDefault() {}};
    const first = attach("舊答案").onsubmit(event);
    const replacement = attach(" 新答案\n");
    const second = replacement.onsubmit(event);
    assert.notEqual(sent[0].key, sent[1].key);
    if (oldStatus === 201) sent[0].resolve();
    else sent[0].reject(Object.assign(new Error("rejected"), {status: oldStatus}));
    await first;
    sent[1].reject(new Error("response lost"));
    await second;

    assert.equal(storage.size, 1);
    assert.equal(replacement.retry.hidden, false);
    const retry = replacement.retry.onclick();
    assert.equal(sent[2].key, sent[1].key);
    assert.deepEqual(sent[2].body, sent[1].body);
    assert.equal(next, 2);
    sent[2].resolve();
    await retry;
    assert.equal(storage.size, 0);
  });
}

test("confirmation locks original text and blocks further submission after replay conflict", async () => {
  const storage = new Map(), sent = [];
  const browser = {
    crypto: {randomUUID: () => "original-key"},
    sessionStorage: {getItem: k => storage.get(k), setItem: (k, v) => storage.set(k, v),
      removeItem: k => storage.delete(k)},
    document: {createElement: () => ({})},
    FormData: class {
      constructor(form) { this.answer = form.input.value; }
      *[Symbol.iterator]() { yield ["i", this.answer]; }
    },
  };
  function load(answer) {
    vm.runInNewContext(fs.readFileSync("src/guided_notes/static/quiz-submission.js", "utf8"), browser);
    const input = {value: answer, addEventListener() {}, setAttribute() {}, removeAttribute() {}};
    const form = {input, children: [], append(node) { this.children.push(node); }};
    const button = {};
    browser.QuizSubmission.attach(form, button, "q", () => ({room: "r", activity: "a", group: 1, operationScope: "page", live: true}),
      async (activity, body, key) => {
        sent.push({activity, body, key});
        if (sent.length === 1) throw new TypeError("lost response");
        if (sent.length === 2) throw Object.assign(new Error("TOO_MANY_ATTEMPTS"), {status: 429});
        throw Object.assign(new Error("SUBMISSION_REPLAY_CONFLICT"), {status: 409});
      }, () => {}, () => {}, new Map([["i", {input, notice: {}}]]))();
    return {form, button, status: form.children[0], retry: form.children.at(-1)};
  }
  const event = {preventDefault() {}};
  const page = load(" 台北 ");
  await page.form.onsubmit(event);
  assert.equal(page.form.input.readOnly, true);
  assert.equal(page.button.disabled, true);
  await page.form.onsubmit(event);
  assert.equal(sent.length, 1);
  await page.retry.onclick();
  assert.match(page.status.textContent, /未確認/);
  await page.retry.onclick();
  assert.deepEqual(sent[0], sent[1]);
  assert.deepEqual(sent[0], sent[2]);
  assert.equal(page.form.input.value, " 台北 ");
  assert.equal(page.retry.disabled, true);
  assert.match(page.status.textContent, /無法核對原送答/);
  const reloaded = load("another draft");
  assert.equal(reloaded.button.disabled, true);
  assert.equal(reloaded.retry.disabled, true);
  assert.match(reloaded.status.textContent, /無法核對原送答/);
  assert.equal(reloaded.form.input.value, " 台北 ");
  assert.equal(reloaded.form.input.readOnly, true);
  await reloaded.retry.onclick();
  assert.equal(sent.length, 3);
});

test("a first refusal never labels the action as an accepted resubmission", async () => {
  const browser = {
    crypto: {randomUUID: () => "unused-key"},
    document: {createElement: () => ({})},
    FormData: class { *[Symbol.iterator]() { yield ["i", "answer"]; } },
  };
  vm.runInNewContext(fs.readFileSync("src/guided_notes/static/quiz-submission.js", "utf8"), browser);
  const cases = [
    [400, "INVALID_ITEMS", /作答欄位/],
    [409, "INVALID_PHASE", /無法送答/],
    [429, "TOO_MANY_ATTEMPTS", /3 秒後/],
    [503, "TEMPORARILY_UNAVAILABLE", /可能已受理/],
  ];
  for (const [status, code, expected] of cases) {
    const form = {children: [], append(node) { this.children.push(node); }};
    const button = {};
    browser.QuizSubmission.attach(form, button, code, () => ({room: "r", activity: "a", group: 1, operationScope: "page"}),
      async () => { throw Object.assign(new Error(code), {status, retryAfter: "3"}); })();
    await form.onsubmit({preventDefault() {}});
    assert.equal(button.textContent, "提交");
    assert.match(form.children[0].textContent, expected);
    assert.equal(form.children[1].hidden, status < 500);
  }
});
