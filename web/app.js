const modes = [
  {
    id: "public_link",
    index: "01",
    name: "\u516c\u4f17\u53f7\u4e3b\u9875",
    glyph: "\u2197",
    title: "\u83b7\u53d6\u516c\u4f17\u53f7\u4e3b\u9875",
    description: "\u8f93\u5165\u4efb\u610f\u4e00\u7bc7\u5df2\u53d1\u5e03\u6587\u7ae0\uff0c\u8bc6\u522b\u516c\u4f17\u53f7\u540d\u79f0\u5e76\u751f\u6210\u53ef\u5728\u5fae\u4fe1\u5ba2\u6237\u7aef\u6253\u5f00\u7684\u4e3b\u9875\u94fe\u63a5\u3002",
    fields: [
      { name: "article_url", label: "\u6587\u7ae0\u94fe\u63a5", hint: "PUBLIC URL", type: "url", full: true, required: true, placeholder: "https://mp.weixin.qq.com/s/..." }
    ]
  },
  {
    id: "article_list",
    index: "02",
    name: "\u5386\u53f2\u5217\u8868",
    glyph: "\u224b",
    title: "\u83b7\u53d6\u5386\u53f2\u6587\u7ae0\u5217\u8868",
    description: "\u4f7f\u7528 Fiddler \u6355\u83b7\u7684 profile_ext \u4f1a\u8bdd\u94fe\u63a5\u6309\u9875\u8bfb\u53d6\u516c\u4f17\u53f7\u5386\u53f2\u6587\u7ae0\uff0c\u5e76\u4fdd\u5b58\u4e3a Excel\u3002",
    fields: [
      { name: "token", label: "\u4f1a\u8bdd\u94fe\u63a5", hint: "PROFILE_EXT", type: "textarea", full: true, required: true, placeholder: "\u7c98\u8d34\u5305\u542b __biz\u3001uin\u3001key\u3001pass_ticket \u7684\u5b8c\u6574\u94fe\u63a5" },
      { name: "all_pages", label: "\u83b7\u53d6\u5168\u90e8\u5386\u53f2", hint: "LONG RUN", type: "switch", description: "\u5f00\u542f\u540e\u5ffd\u7565\u9875\u7801\u8303\u56f4", value: false },
      { name: "page_start", label: "\u5f00\u59cb\u9875", hint: "FROM", type: "number", min: 1, value: 1, className: "conditional-page" },
      { name: "page_end", label: "\u7ed3\u675f\u9875", hint: "TO", type: "number", min: 1, value: 1, className: "conditional-page" }
    ]
  },
  {
    id: "saved_content",
    index: "03",
    name: "\u5df2\u6709\u5217\u8868\u6b63\u6587",
    glyph: "\u2193",
    title: "\u4e0b\u8f7d\u5df2\u6709\u5217\u8868\u6b63\u6587",
    description: "\u8bfb\u53d6\u672c\u5730\u5df2\u6709\u7684\u6587\u7ae0\u5217\u8868 Excel\uff0c\u6309\u516c\u4f17\u53f7\u540d\u79f0\u6279\u91cf\u4fdd\u5b58\u6587\u7ae0\u9875\u9762\u3001\u8d44\u6e90\u4e0e\u6b63\u6587\u3002",
    fields: [
      { name: "nickname", label: "\u516c\u4f17\u53f7\u540d\u79f0", hint: "LOCAL DATA", type: "text", full: true, required: true, placeholder: "\u4f8b\u5982\uff1a\u91d1\u5229\u9ad8\u65b0\u53d1\u5e03" }
    ]
  },
  {
    id: "saved_details",
    index: "04",
    name: "\u5df2\u6709\u5217\u8868\u6307\u6807",
    glyph: "\u25c9",
    title: "\u83b7\u53d6\u5df2\u6709\u5217\u8868\u4e92\u52a8\u6307\u6807",
    description: "\u9488\u5bf9\u672c\u5730\u6587\u7ae0\u5217\u8868\u9010\u7bc7\u83b7\u53d6\u9605\u8bfb\u91cf\u3001\u70b9\u8d5e\u6570\u3001\u8f6c\u53d1\u6570\u3001\u5728\u770b\u6570\u53ca\u8bc4\u8bba\u6570\u636e\u3002",
    fields: [
      { name: "token", label: "\u4f1a\u8bdd\u94fe\u63a5", hint: "SENSITIVE", type: "textarea", full: true, required: true, placeholder: "\u7c98\u8d34\u6700\u65b0\u7684 /mp/profile_ext \u5b8c\u6574\u94fe\u63a5" }
    ]
  },
  {
    id: "single_article",
    index: "05",
    name: "\u5355\u7bc7\u91c7\u96c6",
    glyph: "\u25c7",
    title: "\u91c7\u96c6\u5355\u7bc7\u6587\u7ae0",
    description: "\u65e0\u9700\u5386\u53f2\u5217\u8868\uff0c\u76f4\u63a5\u4fdd\u5b58\u6307\u5b9a\u6587\u7ae0\u7684\u6807\u9898\u3001\u53d1\u5e03\u65f6\u95f4\u3001\u6b63\u6587\u3001HTML \u4e0e\u9875\u9762\u8d44\u6e90\u3002",
    fields: [
      { name: "article_url", label: "\u6587\u7ae0\u94fe\u63a5", hint: "ONE SHOT", type: "url", full: true, required: true, placeholder: "https://mp.weixin.qq.com/s/..." }
    ]
  },
  {
    id: "date_range",
    index: "06",
    name: "\u65f6\u95f4\u5207\u7247",
    glyph: "\u2301",
    title: "\u6309\u65f6\u95f4\u8303\u56f4\u91c7\u96c6",
    description: "\u81ea\u52a8\u5411\u524d\u7ffb\u9875\u5e76\u5728\u8d8a\u8fc7\u5f00\u59cb\u65e5\u671f\u65f6\u505c\u6b62\u3002\u6b63\u6587\u4e0e\u4e92\u52a8\u5feb\u7167\u53ef\u72ec\u7acb\u9009\u62e9\u3002",
    fields: [
      { name: "token", label: "\u4f1a\u8bdd\u94fe\u63a5", hint: "PROFILE_EXT", type: "textarea", full: true, required: true, placeholder: "\u7c98\u8d34\u5305\u542b __biz\u3001uin\u3001key\u3001pass_ticket \u7684\u5b8c\u6574\u94fe\u63a5" },
      { name: "start_date", label: "\u5f00\u59cb\u65e5\u671f", hint: "INCLUSIVE", type: "date", required: true },
      { name: "end_date", label: "\u7ed3\u675f\u65e5\u671f", hint: "INCLUSIVE", type: "date", required: true },
      { name: "download_content", label: "\u4fdd\u5b58\u5b8c\u6574\u6b63\u6587", hint: "HTML + ASSETS", type: "switch", description: "\u540c\u65f6\u4fdd\u5b58\u9875\u9762\u548c\u56fe\u7247\u8d44\u6e90", value: false },
      { name: "download_details", label: "\u83b7\u53d6\u4e92\u52a8\u6570\u636e", hint: "READ + LIKE", type: "switch", description: "\u9605\u8bfb\u3001\u70b9\u8d5e\u3001\u8f6c\u53d1\u3001\u5728\u770b\u53ca\u8bc4\u8bba", value: false }
    ]
  }
];

const state = {
  mode: modes[0],
  taskId: null,
  taskStatus: "idle",
  startedAt: null,
  pollTimer: null,
  elapsedTimer: null,
  lastLogSignature: ""
};

const $ = (selector) => document.querySelector(selector);
const modeNav = $("#modeNav");
const dynamicFields = $("#dynamicFields");
const form = $("#taskForm");
const submitButton = $("#submitButton");
const terminal = $("#terminal");
const taskBadge = $("#taskBadge");
const signalTrack = $("#signalTrack");

const storedSeed = sessionStorage.getItem("field-color-seed");
const seed = storedSeed || String(Math.floor(Math.random() * 300) + 20);
sessionStorage.setItem("field-color-seed", seed);
document.documentElement.style.setProperty("--seed", seed);

function modeHue(index) {
  return (Number(seed) + index * 53) % 360;
}

function renderNavigation() {
  modeNav.replaceChildren();
  modes.forEach((mode, index) => {
    const button = document.createElement("button");
    button.type = "button";
    button.className = "mode-button";
    button.dataset.mode = mode.id;
    button.style.setProperty("--hue", modeHue(index));
    button.innerHTML = `
      <span class="mode-index">${mode.index}</span>
      <span class="mode-name">${mode.name}</span>
      <span class="mode-arrow">\u2192</span>
    `;
    button.addEventListener("click", () => selectMode(mode.id));
    modeNav.append(button);
  });
}

function defaultDateRange() {
  const today = new Date();
  const end = today.toISOString().slice(0, 10);
  const startDate = new Date(today.getFullYear(), today.getMonth(), 1);
  const start = [
    startDate.getFullYear(),
    String(startDate.getMonth() + 1).padStart(2, "0"),
    "01"
  ].join("-");
  return { start, end };
}

function fieldTemplate(field, fieldIndex) {
  const hue = (modeHue(modes.indexOf(state.mode)) + fieldIndex * 31) % 360;
  const classNames = ["field", field.full ? "full" : "", field.className || ""].filter(Boolean).join(" ");

  if (field.type === "switch") {
    return `
      <div class="switch-field ${field.className || ""}" style="--field-hue:${hue}">
        <div class="switch-copy">
          <b>${field.label}</b>
          <small>${field.description || field.hint || ""}</small>
        </div>
        <label class="switch">
          <input type="checkbox" name="${field.name}" ${field.value ? "checked" : ""}>
          <span></span>
        </label>
      </div>
    `;
  }

  const required = field.required ? "required" : "";
  const value = field.value ?? "";
  const common = `name="${field.name}" placeholder="${field.placeholder || ""}" ${required} style="--field-hue:${hue}"`;

  let control;
  if (field.type === "textarea") {
    control = `<textarea ${common} spellcheck="false"></textarea>`;
  } else {
    const min = field.min !== undefined ? `min="${field.min}"` : "";
    control = `<input type="${field.type}" ${common} ${min} value="${value}">`;
  }

  return `
    <div class="${classNames}" style="--field-hue:${hue}">
      <label for="${field.name}"><span>${field.label}</span><small>${field.hint || ""}</small></label>
      <div class="input-wrap">${control}</div>
    </div>
  `;
}

function selectMode(modeId) {
  state.mode = modes.find((mode) => mode.id === modeId) || modes[0];
  const modeIndex = modes.indexOf(state.mode);
  const hue = modeHue(modeIndex);

  document.documentElement.style.setProperty("--active-hue", hue);
  $("#modeEyebrow").textContent = `MODULE ${state.mode.index}`;
  $("#modeTitle").textContent = state.mode.title;
  $("#modeDescription").textContent = state.mode.description;
  $("#modeGlyph").textContent = state.mode.glyph;

  document.querySelectorAll(".mode-button").forEach((button) => {
    button.classList.toggle("active", button.dataset.mode === state.mode.id);
  });

  const dateDefaults = defaultDateRange();
  state.mode.fields.forEach((field) => {
    if (field.name === "start_date") field.value = dateDefaults.start;
    if (field.name === "end_date") field.value = dateDefaults.end;
  });
  dynamicFields.innerHTML = state.mode.fields.map(fieldTemplate).join("");
  bindConditionalFields();
}

function bindConditionalFields() {
  const allPages = form.elements.all_pages;
  if (!allPages) return;

  const refresh = () => {
    document.querySelectorAll(".conditional-page").forEach((element) => {
      element.style.display = allPages.checked ? "none" : "";
    });
  };
  allPages.addEventListener("change", refresh);
  refresh();
}

function formPayload() {
  const payload = { mode: state.mode.id };
  state.mode.fields.forEach((field) => {
    const control = form.elements[field.name];
    if (!control) return;
    if (field.type === "switch") {
      payload[field.name] = control.checked;
    } else if (field.type === "number") {
      payload[field.name] = Number(control.value || 1);
    } else {
      payload[field.name] = control.value.trim();
    }
  });
  return payload;
}

function setTaskVisual(status) {
  const names = {
    idle: "\u5f85\u547d",
    queued: "\u6392\u961f",
    running: "\u6267\u884c\u4e2d",
    completed: "\u5df2\u5b8c\u6210",
    failed: "\u5931\u8d25"
  };
  state.taskStatus = status;
  taskBadge.className = `task-badge ${status}`;
  taskBadge.textContent = names[status] || status;
  signalTrack.classList.toggle("running", ["queued", "running"].includes(status));
  submitButton.disabled = ["queued", "running"].includes(status);
  submitButton.querySelector("span").textContent = submitButton.disabled ? "\u4efb\u52a1\u8fd0\u884c\u4e2d" : "\u5f00\u59cb\u6267\u884c";
}

function renderLogs(logs) {
  const signature = `${logs.length}:${logs.at(-1) || ""}`;
  if (signature === state.lastLogSignature) return;
  state.lastLogSignature = signature;

  terminal.replaceChildren();
  logs.forEach((log) => {
    const line = document.createElement("div");
    line.className = "terminal-line";
    if (/failed|\u5931\u8d25|error|traceback/i.test(log)) line.classList.add("error");
    line.textContent = log;
    terminal.append(line);
  });
  terminal.scrollTop = terminal.scrollHeight;
  $("#lineCount").textContent = String(logs.length).padStart(3, "0");
}

function showClientError(message) {
  renderLogs([`[UI] ${message}`]);
  setTaskVisual("failed");
}

async function submitTask(event) {
  event.preventDefault();
  if (!form.reportValidity()) return;

  setTaskVisual("queued");
  renderLogs(["[UI] \u6b63\u5728\u63d0\u4ea4\u672c\u5730\u4efb\u52a1\u2026"]);

  try {
    const response = await fetch("/api/tasks", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(formPayload())
    });
    const data = await response.json();
    if (!response.ok) throw new Error(data.error || "\u4efb\u52a1\u63d0\u4ea4\u5931\u8d25");

    state.taskId = data.task_id;
    state.startedAt = Date.now();
    state.lastLogSignature = "";
    $("#taskId").textContent = state.taskId;
    startElapsedClock();
    await pollTask();
  } catch (error) {
    showClientError(error.message);
  }
}

async function pollTask() {
  if (!state.taskId) return;

  try {
    const response = await fetch(`/api/tasks/${state.taskId}`, { cache: "no-store" });
    const task = await response.json();
    if (!response.ok) throw new Error(task.error || "\u65e0\u6cd5\u8bfb\u53d6\u4efb\u52a1");

    setTaskVisual(task.status);
    renderLogs(task.logs || []);
    if (task.started_at) {
      state.startedAt = task.started_at * 1000;
    }

    if (["queued", "running"].includes(task.status)) {
      state.pollTimer = window.setTimeout(pollTask, 900);
    } else {
      stopElapsedClock();
    }
  } catch (error) {
    showClientError(error.message);
    stopElapsedClock();
  }
}

function startElapsedClock() {
  stopElapsedClock();
  const tick = () => {
    const elapsed = Math.max(0, Date.now() - (state.startedAt || Date.now()));
    const seconds = Math.floor(elapsed / 1000);
    $("#elapsed").textContent = `${String(Math.floor(seconds / 60)).padStart(2, "0")}:${String(seconds % 60).padStart(2, "0")}`;
  };
  tick();
  state.elapsedTimer = window.setInterval(tick, 1000);
}

function stopElapsedClock() {
  if (state.elapsedTimer) window.clearInterval(state.elapsedTimer);
  state.elapsedTimer = null;
}

async function checkHealth() {
  try {
    const response = await fetch("/api/health", { cache: "no-store" });
    const data = await response.json();
    if (!data.ok) throw new Error("offline");
    $("#healthDot").classList.remove("offline");
    $("#healthText").textContent = `\u672c\u5730\u670d\u52a1\u5728\u7ebf \u00b7 Python ${data.python}`;
  } catch {
    $("#healthDot").classList.add("offline");
    $("#healthText").textContent = "\u672c\u5730\u670d\u52a1\u672a\u8fde\u63a5";
  }
}

function setupTheme() {
  const saved = localStorage.getItem("field-theme-v2") || "light";
  document.body.dataset.theme = saved;
  $("#themeToggle").addEventListener("click", () => {
    const next = document.body.dataset.theme === "dark" ? "light" : "dark";
    document.body.dataset.theme = next;
    localStorage.setItem("field-theme-v2", next);
  });
}

function boot() {
  renderNavigation();
  selectMode("public_link");
  setupTheme();
  setTaskVisual("idle");
  form.addEventListener("submit", submitTask);

  const now = new Date();
  $("#dateStamp").textContent = new Intl.DateTimeFormat("zh-CN", {
    year: "numeric", month: "2-digit", day: "2-digit", weekday: "short"
  }).format(now);
  $("#footerYear").textContent = now.getFullYear();

  checkHealth();
  window.setInterval(checkHealth, 8000);
}

boot();

