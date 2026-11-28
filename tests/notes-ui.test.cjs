const assert = require("node:assert/strict");
const fs = require("node:fs");
const vm = require("node:vm");

function namingScenario() {
  let mode = "source";
  let change;
  const input = {disabled:false,required:false};
  const wrapper = {hidden:false};
  const group = {
    addEventListener(event, callback) {change = callback;},
    querySelector(selector) {
      if (selector === "input[name='custom_title']") return input;
      if (selector === "[data-custom-name]") return wrapper;
      return {value:mode};
    }
  };
  const browser = {document:{querySelectorAll:selector => selector === "[data-name-options]" ? [group] : []}};
  vm.runInNewContext(fs.readFileSync("src/guided_notes/notes/static/notes.js", "utf8"),browser);
  assert.equal(input.disabled,true);
  assert.equal(wrapper.hidden,true);
  mode = "custom";
  change();
  assert.equal(input.disabled,false);
  assert.equal(input.required,true);
  assert.equal(wrapper.hidden,false);
  mode = "source";
  change();
  assert.equal(input.disabled,true);
  assert.equal(input.required,false);
}

function previewActivityScenario(stored, initial, expected) {
  const input = {value: initial};
  const browser = {
    document: {querySelectorAll: selector => selector === "[data-current-activity]" ? [input] : []},
    localStorage: {getItem: () => stored},
  };
  vm.runInNewContext(fs.readFileSync("src/guided_notes/notes/static/notes.js", "utf8"), browser);
  assert.equal(input.value, expected);
}

function writebackConfirmationScenario() {
  const button = {disabled:false};
  let submit;
  const form = {querySelector:() => button, addEventListener:(event, handler) => {submit=handler;}};
  const browser = {document:{querySelectorAll:selector => selector === "form[data-writeback-confirm]" ? [form] : []}};
  vm.runInNewContext(fs.readFileSync("src/guided_notes/notes/static/notes.js", "utf8"), browser);
  submit();
  assert.equal(button.disabled,true);
  assert.match(button.textContent,/回讀/);
}

(async () => {
  namingScenario();
  writebackConfirmationScenario();
  previewActivityScenario('{"id":"last-activity"}', "", "");
  previewActivityScenario('{"id":"last-activity"}', "typed-activity", "typed-activity");
  previewActivityScenario("broken-json", "", "");
  previewActivityScenario('{"id":123}', "", "");
  console.log("Notes naming, preview activity selection, context selection without legacy activity handoff: passed");
})().catch(error => {console.error(error); process.exitCode = 1;});

assert.ok(!fs.readFileSync("src/guided_notes/notes/static/notes.js","utf8").includes('fetch("/activities"'));
assert.ok(!fs.readFileSync("src/guided_notes/notes/templates/notes/catalog.html","utf8").includes("data-activity-form"));
