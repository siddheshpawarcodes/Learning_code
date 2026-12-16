// In-browser code runner: Run buttons on ```js blocks and editable "Starter code" areas.
import { pythonStub } from './pystub.js?v=20261221';
import { workerMain } from './worker-source.js?v=20261221';
import { RUN_TIMEOUT_MS, PY_RUN_TIMEOUT_MS, PYODIDE_BASE, PYODIDE_SRI } from './config.js?v=20261221';
import { pyWorkerMain } from './py-worker-source.js?v=20261221';
import * as store from './store.js?v=20261221';

// The console-style styles live in their own stylesheet, added to the page once.
if (typeof document !== 'undefined' && !document.querySelector('link[data-runner-css]')) {
  const link = document.createElement('link');
  link.rel = 'stylesheet';
  link.href = new URL('../css/runner.css', import.meta.url).href;
  link.setAttribute('data-runner-css', '');
  document.head.appendChild(link);
}

let blobUrl = null;
function workerUrl() {
  if (!blobUrl) {
    const src = '(' + workerMain.toString() + ')();';
    blobUrl = URL.createObjectURL(new Blob([src], { type: 'text/javascript' }));
  }
  return blobUrl;
}

const HLJS_LANGS = new Set(['js', 'javascript', 'json', 'bash', 'sh', 'shell', 'html', 'css', 'ts', 'typescript', 'xml', 'python']);

function highlight(codeEl, lang) {
  if (!window.hljs || !HLJS_LANGS.has(lang) || !window.hljs.getLanguage(lang === 'sh' || lang === 'shell' ? 'bash' : lang)) return;
  try {
    codeEl.className = 'hljs language-' + (lang === 'sh' || lang === 'shell' ? 'bash' : lang);
    window.hljs.highlightElement(codeEl);
  } catch (e) {
    /* leave plain text */
  }
}

function el(tag, cls, text) {
  const n = document.createElement(tag);
  if (cls) n.className = cls;
  if (text != null) n.textContent = text;
  return n;
}

function button(label, cls) {
  const b = el('button', 'btn ' + (cls || ''), label);
  b.type = 'button';
  return b;
}

// ---------------------------------------------------------------------------
// Console-style output panel
// ---------------------------------------------------------------------------
// Parts of each panel (header chip, body, ...) live in this map so the panel is a plain element.
const parts = new WeakMap(); // panel -> { body, chip, onClear }

function makePanel() {
  const root = el('div', 'rn-panel');
  root.hidden = true;
  const head = el('div', 'rn-head');
  const title = el('span', 'rn-title', 'Output');
  const chip = el('span', 'rn-chip');
  chip.setAttribute('role', 'status');
  chip.hidden = true;
  const clear = button('Clear', 'small ghost rn-clear');
  clear.setAttribute('aria-label', 'Clear output');
  head.append(title, chip, clear);
  const body = el('div', 'rn-body');
  body.setAttribute('role', 'log');
  body.setAttribute('aria-label', 'Output');
  body.tabIndex = 0;
  root.append(head, body);
  const p = { body, chip, onClear: null };
  parts.set(root, p);
  clear.addEventListener('click', () => {
    body.textContent = '';
    if (!running.has(root)) chip.hidden = true;
    if (p.onClear) p.onClear();
  });
  return root;
}

function setChip(panel, kind, text) {
  const { chip } = parts.get(panel);
  chip.hidden = false;
  chip.className = 'rn-chip rn-chip-' + kind;
  chip.textContent = text;
}

// Adds a node to the log; keeps following the end of the output unless the learner scrolled up.
function append(panel, node) {
  const { body } = parts.get(panel);
  const stick = body.scrollHeight - body.scrollTop - body.clientHeight < 40;
  body.appendChild(node);
  if (stick) body.scrollTop = body.scrollHeight;
  return node;
}

const LEVEL_LABEL = { error: 'Error: ', warn: 'Warning: ' };

function addLine(panel, level, text) {
  const kind = level === 'error' || level === 'warn' || level === 'info' ? level : 'log';
  const d = el('div', 'rn-ln rn-l-' + kind);
  if (LEVEL_LABEL[kind]) d.appendChild(el('span', 'rn-sr', LEVEL_LABEL[kind]));
  d.appendChild(document.createTextNode(text));
  append(panel, d);
}

function addNote(panel, text) {
  append(panel, el('div', 'rn-note', text));
}

function hasOutput(panel) {
  return !!parts.get(panel).body.querySelector('.rn-ln, .rn-error, .rn-note');
}

function fmtMs(ms) {
  return ms < 1 ? '<1 ms' : Math.round(ms) + ' ms';
}

// ---------- error blocks ----------
function expandTabs(line, col) {
  // tabs are shown as two spaces; returns the text and the caret column to match
  let out = '';
  let caret = 0;
  for (let i = 0; i < line.length; i++) {
    if (i === col - 1) caret = out.length;
    out += line[i] === '\t' ? '  ' : line[i];
  }
  if (col - 1 >= line.length) caret = out.length + (col - 1 - line.length);
  return { text: out, caret };
}

function frameRow(num, width, text, cls) {
  const row = el('div', 'rn-fl' + (cls ? ' ' + cls : ''));
  row.append(el('span', 'rn-fn', num == null ? ' '.repeat(width) : String(num).padStart(width, ' ')), el('span', 'rn-ft', text));
  return row;
}

function codeFrame(code, line, col) {
  const lines = code.replace(/\r\n?/g, '\n').split('\n');
  line = Math.min(Math.max(line, 1), lines.length);
  const from = Math.max(1, line - 1);
  const to = Math.min(lines.length, line + 1);
  const width = String(to).length;
  const pre = el('div', 'rn-frame');
  pre.setAttribute('role', 'group');
  pre.setAttribute('aria-label', 'Code around line ' + line);
  for (let i = from; i <= to; i++) {
    const raw = lines[i - 1];
    if (i !== line) {
      pre.appendChild(frameRow(i, width, expandTabs(raw, 0).text.slice(0, 120), 'rn-fl-ctx'));
      continue;
    }
    let { text, caret } = expandTabs(raw, col || 1);
    if (text.length > 110) {
      const start = Math.max(0, caret - 30);
      text = (start > 0 ? '…' : '') + text.slice(start, start + 100) + (text.length > start + 100 ? '…' : '');
      caret = caret - start + (start > 0 ? 1 : 0);
    }
    pre.appendChild(frameRow(i, width, text, 'rn-fl-hit'));
    if (col) pre.appendChild(frameRow(null, width, ' '.repeat(caret) + '^', 'rn-fl-caret'));
  }
  return pre;
}

const SYNTAX_HINTS = [
  [/end of input/i, 'Something is not closed. Look for a missing }, ) or ].'],
  [/unexpected identifier/i, 'Often a missing comma, operator or quote just before this spot.'],
  [/invalid or unexpected token/i, 'Look for an unclosed quote or a stray character.'],
  [/await is only valid/i, 'Put async before the function that uses await.'],
  [/unexpected token/i, 'Check the characters at and just before this spot.'],
];

function stackList(frames) {
  const rows = [];
  for (const f of frames) {
    const last = rows[rows.length - 1];
    if (last && last.fn === f.fn && last.line === f.line && last.col === f.col) last.n++;
    else rows.push({ fn: f.fn, line: f.line, col: f.col, n: 1 });
  }
  if (rows.length < 2 && !(rows[0] && rows[0].n > 1)) return null;
  const box = el('div', 'rn-stack');
  box.appendChild(el('div', 'rn-stack-title', 'Call stack (your code only)'));
  rows.slice(0, 6).forEach((r) => {
    const where = 'line ' + r.line + ', column ' + r.col;
    let t = 'at ' + (r.fn ? r.fn + '()' : 'the top level of your code') + ' (' + where + ')';
    if (r.n > 1) t += '  repeated ' + r.n + ' times';
    box.appendChild(el('div', 'rn-stack-row', t));
  });
  if (rows.length > 6) box.appendChild(el('div', 'rn-stack-row', '... ' + (rows.length - 6) + ' more'));
  return box;
}

function diffBlock(text) {
  const box = el('div', 'rn-diff');
  text.split('\n').forEach((l) => {
    const cls = l.startsWith('+ ') ? 'rn-diff-act' : l.startsWith('- ') ? 'rn-diff-exp' : 'rn-diff-neutral';
    box.appendChild(el('div', cls, l || ' '));
  });
  return box;
}

function renderError(panel, info, code, pos, hooks) {
  const box = el('div', 'rn-error');
  box.setAttribute('role', 'group');
  const title = info.thrown ? info.text : info.name + (info.code ? ' [' + info.code + ']' : '') + ': ' + info.message;
  box.appendChild(el('div', 'rn-err-title', title));

  let loc = pos || (info.frames && info.frames[0]) || null;
  if (!pos && !info.thrown && /call stack size/i.test(info.message) && info.frames.length > 1) {
    // a stack overflow is raised on entering the function again; point at the call that repeats
    loc = info.frames.find((f) => f.line !== loc.line || f.col !== loc.col) || loc;
  }
  if (loc) {
    const row = el('div', 'rn-loc');
    row.appendChild(document.createTextNode('Line ' + loc.line + (loc.col ? ', column ' + loc.col : '') + ' of your code'));
    if (hooks && hooks.goto) {
      const go = el('button', 'rn-goto', 'Go to line ' + loc.line);
      go.type = 'button';
      go.addEventListener('click', () => hooks.goto(loc.line, loc.col));
      row.appendChild(go);
    }
    box.appendChild(row);
  }

  const a = info.assertion;
  if (a) {
    if (a.rows) {
      const g = el('div', 'rn-vals');
      g.append(el('span', 'rn-val-label rn-val-exp', 'Expected'), el('span', 'rn-val-text', a.expected));
      g.append(el('span', 'rn-val-label rn-val-act', 'Actual'), el('span', 'rn-val-text', a.actual));
      box.appendChild(g);
    } else if (a.detail && a.operator === 'deepStrictEqual') {
      box.appendChild(diffBlock(a.detail));
    } else if (a.detail) {
      box.appendChild(el('pre', 'rn-detail', a.detail));
    }
  }

  if (loc) box.appendChild(codeFrame(code, loc.line, loc.col));

  if (info.syntax) {
    const hint = SYNTAX_HINTS.find((h) => h[0].test(info.message));
    if (hint) box.appendChild(el('div', 'rn-hint', hint[1]));
  }
  if (info.frames && info.frames.length) {
    const st = stackList(info.frames);
    if (st) box.appendChild(st);
  }
  append(panel, box);

  // make the start of a tall error visible instead of its tail
  const { body } = parts.get(panel);
  if (box.offsetHeight > body.clientHeight) body.scrollTop = Math.max(0, box.offsetTop - 6);
  if (loc && hooks && hooks.onError) hooks.onError(loc);
}

// ---------- syntax errors: find line and column ----------
// A syntax error thrown by the Function constructor has no position. A script in a throwaway worker
// does: the browser reports the exact line and column when it fails to parse. The code is first
// wrapped in a function whose opening sits on line 1, so only line 1 needs its column shifted.
// A stray closing brace ends that wrapper early and is only noticed at the very end, so in that
// case the code is parsed once more as a plain script to find the real spot.
const PROBE_PREFIX = 'postMessage(1);async function __u(require,module,exports,__filename,__dirname){';
const PROBE_PLAIN = 'postMessage(1);';

function probeParse(source, prefixLen) {
  return new Promise((resolve) => {
    let url = '';
    let w = null;
    let timer = 0;
    let settled = false;
    const done = (r) => {
      if (settled) return;
      settled = true;
      clearTimeout(timer);
      try {
        w && w.terminate();
        url && URL.revokeObjectURL(url);
      } catch (e) {
        /* ignore */
      }
      resolve(r);
    };
    try {
      url = URL.createObjectURL(new Blob([source], { type: 'text/javascript' }));
      w = new Worker(url);
    } catch (e) {
      return done(null);
    }
    w.onmessage = () => done(null); // parsed fine
    w.onerror = (ev) => {
      ev.preventDefault();
      if (!ev.lineno) return done(null);
      const message = String(ev.message || '').replace(/^Uncaught\s+\w*Error:\s*/, '');
      done({ line: ev.lineno, col: ev.lineno === 1 ? (ev.colno || 1) - prefixLen : ev.colno || 1, message });
    };
    timer = setTimeout(() => done(null), 2000);
  });
}

async function locateSyntaxError(code) {
  const lines = code.replace(/\r\n?/g, '\n').split('\n');
  let r = await probeParse(PROBE_PREFIX + code + '\n}', PROBE_PREFIX.length);
  if (!r) return null;
  if (r.line > lines.length) {
    if (!/end of input/i.test(r.message)) {
      const plain = await probeParse(PROBE_PLAIN + code, PROBE_PLAIN.length);
      if (plain && plain.line <= lines.length && !/await|illegal return/i.test(plain.message)) return plain;
    }
    r = { line: lines.length, col: lines[lines.length - 1].length + 1, message: r.message };
  }
  return { line: r.line, col: Math.max(1, r.col), message: r.message };
}

// ---------------------------------------------------------------------------
// Running
// ---------------------------------------------------------------------------
const running = new WeakMap(); // output panel -> { worker, timer, onEnd, settled }

function stopRun(panel, byLearner) {
  const r = running.get(panel);
  if (!r) return;
  clearTimeout(r.timer);
  r.worker.terminate();
  running.delete(panel);
  if (byLearner) {
    addNote(panel, 'Stopped.');
    setChip(panel, 'warn', 'Stopped');
  }
  if (r.onEnd) r.onEnd();
}

// hooks (optional): { onError({line, col}), goto(line, col) } used by the editable editor.
export function runCode(code, panel, onStart, onEnd, hooks) {
  stopRun(panel);
  const { body } = parts.get(panel);
  panel.hidden = false;
  body.textContent = '';
  setChip(panel, 'run', 'Running...');
  // bring the panel into view only if it starts below the visible area; never scroll further than needed
  if (panel.getBoundingClientRect().top > window.innerHeight - 70) {
    const calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    panel.scrollIntoView({ block: 'nearest', behavior: calm ? 'auto' : 'smooth' });
  }
  let worker;
  try {
    worker = new Worker(workerUrl());
  } catch (e) {
    addLine(panel, 'error', 'This browser could not start a Web Worker: ' + e.message);
    setChip(panel, 'err', 'Error');
    return;
  }
  const rec = { worker, onEnd, timer: 0, settled: false };
  running.set(panel, rec);
  onStart && onStart();

  const end = () => {
    clearTimeout(rec.timer);
    worker.terminate();
    if (running.get(panel) === rec) running.delete(panel);
    onEnd && onEnd();
  };
  const conclude = (kind, text) => {
    if (!hasOutput(panel)) append(panel, el('div', 'rn-empty', '(no output)'));
    setChip(panel, kind, text);
    end();
  };

  worker.onmessage = (ev) => {
    const m = ev.data;
    if (rec.settled || running.get(panel) !== rec) return;
    if (m.t === 'out') {
      addLine(panel, m.level, m.text);
    } else if (m.t === 'exit') {
      addNote(panel, 'Process exited with code ' + m.code + '.');
    } else if (m.t === 'error') {
      if (m.error.syntax) {
        rec.settled = true;
        clearTimeout(rec.timer);
        locateSyntaxError(code).then((pos) => {
          if (running.get(panel) !== rec) return;
          if (pos && pos.message) m.error.message = pos.message;
          renderError(panel, m.error, code, pos, hooks);
          conclude('err', 'Error');
        });
        return;
      }
      renderError(panel, m.error, code, null, hooks);
    } else if (m.t === 'done') {
      rec.settled = true;
      if (m.hadError) conclude('err', 'Error');
      else if (m.exitCode) conclude('warn', 'Exit code ' + m.exitCode);
      else conclude('ok', 'Done in ' + fmtMs(m.ms || 0));
    }
  };
  worker.onerror = (ev) => {
    ev.preventDefault();
    if (rec.settled) return;
    rec.settled = true;
    append(panel, el('div', 'rn-error')).appendChild(el('div', 'rn-err-title', 'The code runner failed: ' + (ev.message || 'it could not start.')));
    conclude('err', 'Error');
  };
  rec.timer = setTimeout(() => {
    if (rec.settled) return;
    rec.settled = true;
    const box = el('div', 'rn-error rn-error-warn');
    box.appendChild(el('div', 'rn-err-title', 'Stopped: ran longer than ' + RUN_TIMEOUT_MS / 1000 + ' seconds.'));
    box.appendChild(el('div', 'rn-hint', 'Check for an endless loop.' + (hasOutput(panel) ? ' The output above was printed before the run was stopped.' : '')));
    append(panel, box);
    conclude('warn', 'Stopped: timed out');
  }, RUN_TIMEOUT_MS);
  worker.postMessage({ code });
}

// ---------------------------------------------------------------------------
// Python runs: Pyodide inside ONE shared worker (see py-worker-source.js), so the runtime is
// downloaded and started once per visit. Stop and timeouts end that worker; the next run starts a new one.
// ---------------------------------------------------------------------------
let pyWorker = null;
let pyBlobUrl = null;
let activePyPanel = null;

function getPyWorker() {
  if (!pyWorker) {
    if (!pyBlobUrl) pyBlobUrl = URL.createObjectURL(new Blob(['(' + pyWorkerMain.toString() + ')();'], { type: 'text/javascript' }));
    pyWorker = new Worker(pyBlobUrl);
  }
  return pyWorker;
}

function killPyWorker() {
  if (pyWorker) {
    pyWorker.terminate();
    pyWorker = null;
  }
}

// The last traceback frame that sits in the learner's own file (used for the red line marker).
function pyErrorLine(text, name) {
  const re = new RegExp('File "' + name.replace(/[.*+?^${}()|[\]\\]/g, '\\$&') + '", line (\\d+)', 'g');
  let line = 0;
  let m;
  while ((m = re.exec(text))) line = Number(m[1]);
  return line;
}

// hooks (optional): { onError({line, col}) } used by the editable editor.
export function runPython(code, name, panel, onStart, onEnd, hooks) {
  stopRun(panel);
  if (activePyPanel && activePyPanel !== panel) stopRun(activePyPanel, true);
  const { body } = parts.get(panel);
  panel.hidden = false;
  body.textContent = '';
  setChip(panel, 'run', 'Starting...');
  if (panel.getBoundingClientRect().top > window.innerHeight - 70) {
    const calm = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    panel.scrollIntoView({ block: 'nearest', behavior: calm ? 'auto' : 'smooth' });
  }
  let worker;
  try {
    worker = getPyWorker();
  } catch (e) {
    addLine(panel, 'error', 'This browser could not start a Web Worker: ' + e.message);
    setChip(panel, 'err', 'Error');
    return;
  }
  const rec = { worker: { terminate: killPyWorker }, onEnd, timer: 0, settled: false };
  running.set(panel, rec);
  activePyPanel = panel;
  onStart && onStart();

  const end = () => {
    clearTimeout(rec.timer);
    if (running.get(panel) === rec) running.delete(panel);
    if (activePyPanel === panel) activePyPanel = null;
    onEnd && onEnd();
  };
  const conclude = (kind, text) => {
    if (!hasOutput(panel)) append(panel, el('div', 'rn-empty', '(no output)'));
    setChip(panel, kind, text);
    end();
  };
  const fail = (title, hint, warn) => {
    const box = append(panel, el('div', 'rn-error' + (warn ? ' rn-error-warn' : '')));
    box.appendChild(el('div', 'rn-err-title', title));
    if (hint) box.appendChild(el('div', 'rn-hint', hint));
    return box;
  };

  worker.onmessage = (ev) => {
    const m = ev.data;
    if (rec.settled || running.get(panel) !== rec) return;
    if (m.t === 'status') {
      setChip(panel, 'run', 'Loading Python...');
      addNote(panel, m.text);
    } else if (m.t === 'started') {
      setChip(panel, 'run', 'Running...');
      rec.timer = setTimeout(() => {
        if (rec.settled) return;
        rec.settled = true;
        killPyWorker();
        fail('Stopped: ran longer than ' + PY_RUN_TIMEOUT_MS / 1000 + ' seconds.', 'Check for an endless loop (a while loop that never ends).' + (hasOutput(panel) ? ' The output above was printed before the run was stopped.' : ''), true);
        conclude('warn', 'Stopped: timed out');
      }, PY_RUN_TIMEOUT_MS);
    } else if (m.t === 'out') {
      addLine(panel, m.level, m.text);
    } else if (m.t === 'error') {
      rec.settled = true;
      if (m.kind === 'python') {
        const box = fail('Python stopped with an error');
        box.appendChild(el('pre', 'rn-trace', m.text));
        if (/EOFError: EOF when reading a line/.test(m.text)) {
          box.appendChild(el('div', 'rn-hint', 'input() cannot wait for typing here. Put the value in a variable instead, or run the file on your computer with python3.'));
        }
        const line = pyErrorLine(m.text, name);
        if (line && hooks && hooks.onError) hooks.onError({ line, col: 1 });
      } else {
        killPyWorker(); // so the next Run starts a fresh download
        fail('The Python runtime failed: ' + m.text, 'Check your internet connection and press Run again. You can also run this file on your computer with python3.');
      }
      conclude('err', 'Error');
    } else if (m.t === 'done') {
      rec.settled = true;
      conclude('ok', 'Done in ' + fmtMs(m.ms || 0));
    }
  };
  worker.onerror = (ev) => {
    ev.preventDefault();
    if (rec.settled) return;
    rec.settled = true;
    killPyWorker();
    fail('The Python runner failed: ' + (ev.message || 'it could not start.'), 'Check your internet connection and press Run again.');
    conclude('err', 'Error');
  };
  worker.postMessage({ code, name, cfg: { base: PYODIDE_BASE, integrity: PYODIDE_SRI } });
}

// ---------------------------------------------------------------------------
// Static runnable block
// ---------------------------------------------------------------------------
function buildBlock(pre, lang, runnable, name) {
  const codeEl = pre.querySelector('code') || pre;
  const code = codeEl.textContent.replace(/\n$/, '');
  highlight(codeEl, lang);

  const wrap = el('div', 'cb');
  const bar = el('div', 'cb-bar');
  bar.appendChild(el('span', 'cb-lang', lang || 'text'));
  const actions = el('span', 'cb-actions');
  const copy = button('Copy', 'small ghost');
  copy.addEventListener('click', async () => {
    try {
      await navigator.clipboard.writeText(code);
      copy.textContent = 'Copied';
    } catch (e) {
      copy.textContent = 'Press Ctrl+C';
    }
    setTimeout(() => (copy.textContent = 'Copy'), 1500);
  });
  actions.appendChild(copy);
  let panel = null;
  if (runnable) {
    panel = makePanel();
    const run = button('Run', 'small primary');
    run.setAttribute('aria-label', 'Run this code');
    run.addEventListener('click', () => {
      if (running.has(panel)) return stopRun(panel, true);
      const go = runnable === 'py' ? runPython.bind(null, code, name || 'lesson.py') : runCode.bind(null, code);
      go(
        panel,
        () => (run.textContent = 'Stop'),
        () => (run.textContent = 'Run')
      );
    });
    actions.appendChild(run);
  }
  bar.appendChild(actions);
  pre.replaceWith(wrap);
  wrap.appendChild(bar);
  wrap.appendChild(pre);
  if (panel) wrap.appendChild(panel);
}

// ---------------------------------------------------------------------------
// Editable starter code
// ---------------------------------------------------------------------------
function insertText(ta, text) {
  ta.focus();
  if (document.execCommand && document.execCommand('insertText', false, text)) return;
  ta.setRangeText(text, ta.selectionStart, ta.selectionEnd, 'end');
  ta.dispatchEvent(new Event('input', { bubbles: true }));
}

function handleTab(ta, shift, unit = '  ') {
  const { value, selectionStart: s, selectionEnd: e } = ta;
  if (s === e && !shift) return insertText(ta, unit);
  const lineStart = value.lastIndexOf('\n', s - 1) + 1;
  const block = value.slice(lineStart, e);
  const lines = block.split('\n');
  let first = 0;
  let total = 0;
  const out = lines.map((l, i) => {
    if (shift) {
      const m = new RegExp('^( {1,' + unit.length + '}|\t)').exec(l);
      const cut = m ? m[0].length : 0;
      if (i === 0) first = -cut;
      total -= cut;
      return l.slice(cut);
    }
    if (i === 0) first = unit.length;
    total += unit.length;
    return unit + l;
  });
  ta.setRangeText(out.join('\n'), lineStart, e, 'preserve');
  ta.selectionStart = Math.max(lineStart, s + first);
  ta.selectionEnd = e + total;
  ta.dispatchEvent(new Event('input', { bubbles: true }));
}

// opts (optional): { py: { name } } makes this a Python editor that runs with Pyodide.
function buildEditor(pre, starter, draftKey, opts) {
  const py = opts && opts.py;
  const wrap = el('div', 'cb editor');
  const bar = el('div', 'cb-bar');
  bar.appendChild(el('span', 'cb-lang', py ? 'python - editable' : 'js - editable'));
  const actions = el('span', 'cb-actions');
  const reset = button('Reset', 'small ghost');
  const run = button('Run', 'small primary');
  run.setAttribute('aria-label', 'Run your code');
  run.title = 'Run (Ctrl+Enter or Cmd+Enter)';
  actions.append(reset, run);
  bar.appendChild(actions);

  const area = el('div', 'ed-area');
  const gutter = el('div', 'gutter');
  gutter.setAttribute('aria-hidden', 'true');
  const ta = document.createElement('textarea');
  ta.className = 'ed-text';
  ta.setAttribute('aria-label', py ? 'Editable Python code' : 'Editable starter code');
  ta.setAttribute('wrap', 'off');
  ta.spellcheck = false;
  ta.autocapitalize = 'off';
  ta.setAttribute('autocorrect', 'off');
  ta.autocomplete = 'off';
  const saved = store.getDraft(draftKey);
  ta.value = typeof saved === 'string' ? saved : starter;

  // Error marker: a red line number over the gutter and a soft band across the failing line.
  // Both are absolutely positioned layers (the gutter and textarea are left untouched), placed
  // from the textarea's line height and scroll position, and clipped to the editor area.
  const marks = el('div', 'rn-marks');
  marks.setAttribute('aria-hidden', 'true');
  const band = el('div', 'rn-band');
  const gnum = el('div', 'rn-gnum');
  marks.append(band, gnum);
  area.append(gutter, ta, marks);
  let errLine = 0;

  const metrics = () => {
    const cs = getComputedStyle(ta);
    let lh = parseFloat(cs.lineHeight);
    if (!(lh > 0)) lh = parseFloat(cs.fontSize) * 1.55;
    return { lh, pad: parseFloat(cs.paddingTop) || 0 };
  };
  const placeMarker = () => {
    if (!errLine) return;
    const { lh, pad } = metrics();
    const top = pad + (errLine - 1) * lh - ta.scrollTop;
    const gw = gutter.offsetWidth;
    band.style.cssText = 'top:' + top + 'px;height:' + lh + 'px;left:' + gw + 'px';
    gnum.style.cssText = 'top:' + top + 'px;height:' + lh + 'px;width:' + gw + 'px;line-height:' + lh + 'px;font:' + getComputedStyle(gutter).font + ';line-height:' + lh + 'px';
  };
  const clearMarker = () => {
    if (!errLine) return;
    errLine = 0;
    marks.classList.remove('on');
    ta.removeAttribute('aria-invalid');
  };
  const showLine = (line) => {
    const { lh, pad } = metrics();
    const top = pad + (line - 1) * lh;
    if (top < ta.scrollTop || top + lh > ta.scrollTop + ta.clientHeight) ta.scrollTop = Math.max(0, top - ta.clientHeight / 2);
  };
  const markLine = (loc) => {
    errLine = loc.line;
    ta.setAttribute('aria-invalid', 'true');
    gnum.textContent = String(loc.line);
    marks.classList.add('on');
    showLine(loc.line);
    placeMarker();
  };
  const goTo = (line, col) => {
    const lines = ta.value.split('\n');
    let off = 0;
    for (let i = 0; i < Math.min(line - 1, lines.length); i++) off += lines[i].length + 1;
    off += Math.min(Math.max((col || 1) - 1, 0), (lines[line - 1] || '').length);
    ta.focus({ preventScroll: true });
    ta.setSelectionRange(off, off);
    showLine(line);
    placeMarker();
  };

  const hint = el('p', 'ed-hint');
  if (py) {
    hint.append(
      'Change anything, then press Run: read, run, change, run. A lesson prints ',
      el('code', '', 'OK'),
      ' on its last line when all its checks pass. Your edits are kept in this browser; Reset restores the lesson. Ctrl+Enter (Cmd+Enter on Mac) runs. Tab indents; press Esc then Tab to leave the box.'
    );
  } else {
    hint.append(
      'Add your own checks under the function, for example ',
      el('code', '', "assert.equal(fn(1), 1);"),
      '. ',
      el('code', '', 'assert'),
      ' is ready to use. Ctrl+Enter (Cmd+Enter on Mac) runs. Tab indents; press Esc then Tab to leave the box.'
    );
  }
  const panel = makePanel();
  parts.get(panel).onClear = clearMarker;

  const layout = () => {
    const n = ta.value.split('\n').length;
    ta.rows = Math.min(Math.max(n, 4), py ? 32 : 26);
    let g = '';
    for (let i = 1; i <= n; i++) g += i + '\n';
    gutter.textContent = g;
    gutter.scrollTop = ta.scrollTop;
  };
  let saveTimer = 0;
  ta.addEventListener('input', () => {
    clearMarker();
    layout();
    clearTimeout(saveTimer);
    saveTimer = setTimeout(() => store.setDraft(draftKey, ta.value === starter ? null : ta.value), 400);
  });
  ta.addEventListener('scroll', () => {
    gutter.scrollTop = ta.scrollTop;
    placeMarker();
  });
  if (typeof ResizeObserver !== 'undefined') new ResizeObserver(placeMarker).observe(area);
  let escaped = false;
  const doRun = () => {
    clearMarker();
    const onStart = () => (run.textContent = 'Stop');
    const onEnd = () => (run.textContent = 'Run');
    if (py) runPython(ta.value, py.name, panel, onStart, onEnd, { onError: markLine });
    else runCode(ta.value, panel, onStart, onEnd, { onError: markLine, goto: goTo });
  };
  ta.addEventListener('keydown', (ev) => {
    if (ev.key === 'Tab' && !ev.ctrlKey && !ev.metaKey && !ev.altKey) {
      if (escaped) return;
      ev.preventDefault();
      handleTab(ta, ev.shiftKey, py ? '    ' : '  ');
    } else if (ev.key === 'Enter' && (ev.ctrlKey || ev.metaKey)) {
      ev.preventDefault();
      doRun();
    } else {
      escaped = ev.key === 'Escape';
    }
  });
  ta.addEventListener('blur', () => (escaped = false));

  run.addEventListener('click', () => {
    if (running.has(panel)) return stopRun(panel, true);
    doRun();
  });
  reset.addEventListener('click', () => {
    ta.value = starter;
    store.setDraft(draftKey, null);
    stopRun(panel);
    clearMarker();
    parts.get(panel).body.textContent = '';
    panel.hidden = true;
    layout();
  });

  wrap.append(bar, area, hint, panel);
  pre.replaceWith(wrap);
  layout();
}

// Find every fenced block under `root` and give it a header, Run button or editor.
export function decorateCode(root, ctx) {
  const pres = Array.from(root.querySelectorAll('pre')).filter((p) => !p.closest('.cb'));
  for (const pre of pres) {
    const codeEl = pre.querySelector('code');
    if (!codeEl) continue;
    const m = /language-([\w-]+)/.exec(codeEl.className);
    const lang = m ? m[1].toLowerCase() : '';
    const isJs = lang === 'js' || lang === 'javascript';
    const isPy = lang === 'python' || lang === 'py';

    // A whole Python lesson file that can run in the browser -> editable area
    if (isPy && ctx.python === 'edit') {
      buildEditor(pre, codeEl.textContent.replace(/\n$/, ''), ctx.path + '|' + ctx.key, { py: { name: ctx.name || 'lesson.py' } });
      continue;
    }

    // A whole JavaScript track lesson: editable and runnable, or (needs Node or a terminal) read-only
    if (isJs && ctx.js === 'edit') {
      buildEditor(pre, codeEl.textContent.replace(/\n$/, ''), ctx.path + '|' + ctx.key);
      continue;
    }
    if (isJs && ctx.js === 'view') {
      buildBlock(pre, lang, false);
      continue;
    }

    // "Starter code" list item -> editable area, with a Python stub of the same problem folded under it
    const li = isJs ? pre.closest('li') : null;
    const label = li && li.querySelector('strong');
    if (label && /^starter code/i.test(label.textContent.trim())) {
      const starter = codeEl.textContent.replace(/\n$/, '');
      const stub = pythonStub(starter);
      if (stub) {
        const det = el('details', 'py-stub');
        det.appendChild(el('summary', '', 'Prefer Python? Solve this problem in Python instead'));
        const stubPre = document.createElement('pre');
        const stubCode = document.createElement('code');
        stubCode.className = 'language-python';
        stubCode.textContent = stub.replace(/\n$/, '');
        stubPre.appendChild(stubCode);
        det.appendChild(stubPre);
        pre.after(det);
        buildEditor(stubPre, stub.replace(/\n$/, ''), ctx.path + '|' + ctx.key + '|py', { py: { name: 'solution.py' } });
      }
      buildEditor(pre, starter, ctx.path + '|' + ctx.key);
      continue;
    }
    buildBlock(pre, lang, isJs ? 'js' : false);
  }
}
