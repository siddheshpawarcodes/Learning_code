// localStorage-backed progress store. Falls back to memory if storage is blocked.
const KEY = 'jsdsa.v1';
const THEME_KEY = 'jsdsa.theme';
let state = null;
const listeners = new Set();

function blank() {
  return { checks: {}, totals: {}, done: {}, drafts: {}, last: null, doneAt: {}, days: {}, probs: {} };
}

function load() {
  if (state) return state;
  try {
    const parsed = JSON.parse(localStorage.getItem(KEY) || 'null');
    state = parsed && typeof parsed === 'object' ? Object.assign(blank(), parsed) : blank();
  } catch (e) {
    state = blank();
  }
  return state;
}

function save(silent) {
  try {
    localStorage.setItem(KEY, JSON.stringify(state));
  } catch (e) {
    /* storage unavailable: progress lives in memory for this visit */
  }
  if (!silent) listeners.forEach((fn) => fn());
}

export function onChange(fn) {
  listeners.add(fn);
}

export function isChecked(path, index) {
  const c = load().checks[path];
  return !!(c && c[index]);
}

// Local calendar day as YYYY-MM-DD, used for the study streak.
function dayKey(ms) {
  const d = new Date(ms);
  return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
}

function stampDay(s) {
  s.days[dayKey(Date.now())] = 1;
  const keys = Object.keys(s.days);
  if (keys.length > 400) keys.sort().slice(0, keys.length - 400).forEach((k) => delete s.days[k]);
}

export function setChecked(path, index, value) {
  const s = load();
  if (value) stampDay(s);
  const c = s.checks[path] || (s.checks[path] = {});
  if (value) c[index] = 1;
  else delete c[index];
  if (!Object.keys(c).length) delete s.checks[path];
  save();
}

export function countChecked(path) {
  const c = load().checks[path];
  return c ? Object.keys(c).length : 0;
}

export function setTotal(path, n) {
  const s = load();
  if (s.totals[path] !== n) {
    s.totals[path] = n;
    save(true);
  }
}

export function getTotal(path) {
  return load().totals[path] || 0;
}

export function isDone(id) {
  return !!load().done[id];
}

export function setDone(id, value) {
  const s = load();
  if (value) {
    s.done[id] = 1;
    s.doneAt[id] = Date.now();
    stampDay(s);
  } else {
    delete s.done[id];
    delete s.doneAt[id];
  }
  save();
}

// Problem groups: for each practice file, the [firstCheckboxIndex, count] of every problem.
// Learned when the file is rendered or fetched; lets us count problems instead of raw ticks.
export function setProblems(path, groups) {
  const s = load();
  const old = JSON.stringify(s.probs[path] || null);
  if (old !== JSON.stringify(groups)) {
    s.probs[path] = groups;
    save(true);
  }
}

export function problemTotal(path) {
  const g = load().probs[path];
  return g ? g.length : 0;
}

// Number of problems with at least one tick (Attempted or Solved).
export function countProblems(path) {
  const g = load().probs[path];
  const c = load().checks[path];
  if (!g || !c) return 0;
  return g.filter(([start, n]) => {
    for (let i = start; i < start + n; i++) if (c[i]) return true;
    return false;
  }).length;
}

// Topics finished in the last 7 days and the current streak of days with any tick.
export function weekStats() {
  const s = load();
  const now = Date.now();
  const week = Object.keys(s.done).filter((id) => s.doneAt[id] && now - s.doneAt[id] <= 7 * 864e5).length;
  let streak = 0;
  const d = new Date();
  if (!s.days[dayKey(d.getTime())]) d.setDate(d.getDate() - 1); // today not studied yet: streak still alive
  while (s.days[dayKey(d.getTime())]) {
    streak++;
    d.setDate(d.getDate() - 1);
  }
  return { week, streak };
}

export function getLast() {
  return load().last;
}

export function setLast(path, title) {
  load().last = { path, title, at: Date.now() };
  save(true);
}

export function getDraft(key) {
  return load().drafts[key];
}

export function setDraft(key, text) {
  const s = load();
  if (text == null) delete s.drafts[key];
  else s.drafts[key] = text;
  save(true);
}

export function exportData() {
  const s = load();
  return {
    app: 'jsdsa-progress',
    version: 1,
    exportedAt: new Date().toISOString(),
    data: { checks: s.checks, totals: s.totals, done: s.done, drafts: s.drafts, last: s.last, doneAt: s.doneAt, days: s.days, probs: s.probs },
  };
}

// Returns an error string, or null on success.
export function importData(obj) {
  if (!obj || obj.app !== 'jsdsa-progress' || !obj.data || typeof obj.data !== 'object') {
    return 'This file is not a progress export from this site.';
  }
  const d = obj.data;
  const next = blank();
  for (const k of ['checks', 'totals', 'done', 'drafts', 'doneAt', 'days', 'probs']) {
    if (d[k] && typeof d[k] === 'object' && !Array.isArray(d[k])) next[k] = d[k];
  }
  next.last = d.last && typeof d.last === 'object' ? d.last : null;
  state = next;
  save();
  return null;
}

export function resetAll() {
  state = blank();
  save();
}

export function getTheme() {
  try {
    return localStorage.getItem(THEME_KEY);
  } catch (e) {
    return null;
  }
}

export function setTheme(t) {
  try {
    localStorage.setItem(THEME_KEY, t);
  } catch (e) {
    /* ignore */
  }
}
