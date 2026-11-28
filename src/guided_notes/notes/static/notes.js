"use strict";
for (const form of document.querySelectorAll("form[data-writeback-confirm]")) {
  form.addEventListener("submit", () => {
    const button = form.querySelector("button");
    button.disabled = true;
    button.textContent = "正在回填與回讀，請稍候…";
  });
}
for (const group of document.querySelectorAll("[data-name-options]")) {
  const input = group.querySelector("input[name='custom_title']");
  const wrapper = group.querySelector("[data-custom-name]");
  const update = () => {
    const custom = group.querySelector("input[name='name_mode']:checked").value === "custom";
    input.disabled = !custom;
    input.required = custom;
    wrapper.hidden = !custom;
  };
  group.addEventListener("change", update);
  update();
}
