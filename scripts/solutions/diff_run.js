// Usage: node diff_run.js <topic dir> <out.json>
// Runs every JavaScript reference solution of a topic with its top-level functions and classes instrumented, and records
// each call made from the top level (arguments before/after, result, thrown error) as JSON.
'use strict';
const fs = require('fs');
const vm = require('vm');
const path = require('path');

const topicDir = process.argv[2];
const outFile = process.argv[3];
const only = process.argv[4] ? new Set(process.argv[4].split(',').map(Number)) : null;
const text = fs.readFileSync(path.join(topicDir, 'problems.md'), 'utf8');
const chunks = text.split('## Solutions and Explanations')[1].split(/\n### Solution (\d+): /).slice(1);

const PRELUDE = `
const __UN = Symbol('un');
let __depth = 0; let __nextId = 1; const __ids = new WeakMap(); const __wrapped = new Set();
function __idOf(o) { if (!__ids.has(o)) __ids.set(o, __nextId++); return __ids.get(o); }
function __enc(v, d) {
  d = d || 0; if (d > 40) throw __UN;
  if (v === undefined || v === null) return null;
  const t = typeof v;
  if (t === 'number') return Number.isFinite(v) ? v : { $n: String(v) };
  if (t === 'string' || t === 'boolean') return v;
  if (Array.isArray(v)) return v.map((x) => __enc(x, d + 1));
  if (t === 'object' && Object.getPrototypeOf(v) === Object.prototype) {
    const o = {}; for (const k of Object.keys(v)) o[k] = __enc(v[k], d + 1); return o;
  }
  if (t === 'object' && v.constructor && (v.constructor.name === 'TreeNode' || v.constructor.name === 'ListNode')) {
    const f = {}; for (const k of Object.keys(v)) f[k] = __enc(v[k], d + 1);
    return { $node: v.constructor.name, f };
  }
  if (t === 'object' && __wrapped.has(v.constructor)) return { $inst: __idOf(v) };
  throw __UN;
}
function __state(obj) {
  const st = {};
  for (const k of Object.keys(obj)) { try { st[k] = __enc(obj[k]); } catch (e) { if (e !== __UN) throw e; } }
  return JSON.stringify(st).length < 3000 ? st : null;
}
function __try(v) { try { return { ok: true, v: __enc(v) }; } catch (e) { if (e === __UN) return { ok: false }; throw e; } }
function __call(kind, extra, fn, self, args) {
  const before = args.map(__try);
  __depth++;
  let result; let threw = null;
  try { result = fn.apply(self, args); } catch (e) { threw = e; } finally { __depth--; }
  __emit(JSON.stringify(Object.assign({ kind, before, after: args.map(__try), result: threw ? null : __try(result), threw: threw ? String((threw && threw.name) || threw) : null, state: kind === 'method' ? __state(self) : null, res_state: (!threw && result && typeof result === 'object' && __wrapped.has(result.constructor)) ? __state(result) : null }, extra)));
  if (threw) throw threw;
  return result;
}
function __wrapFn(f, name) {
  return function (...args) { return __depth > 0 ? f.apply(this, args) : __call('fn', { name }, f, this, args); };
}
function __wrapClass(C, cname) {
  const W = class extends C {
    constructor(...args) {
      const log = __depth === 0;
      const before = log ? args.map(__try) : null;
      __depth++;
      try { super(...args); } finally { __depth--; }
      if (log) { const id = __idOf(this); __emit(JSON.stringify({ kind: 'new', cls: cname, inst: id, before, state: __state(this) })); }
    }
  };
  Object.defineProperty(W, 'name', { value: C.name });
  __wrapped.add(W); __wrapped.add(C);
  for (const m of Object.getOwnPropertyNames(C.prototype)) {
    if (m === 'constructor') continue;
    const d = Object.getOwnPropertyDescriptor(C.prototype, m);
    if (typeof d.value !== 'function') continue;
    const orig = d.value;
    C.prototype[m] = function (...args) {
      if (__depth > 0) return orig.apply(this, args);
      const id = __idOf(this);
      return __call('method', { cls: cname, inst: id, name: m }, orig, this, args);
    };
  }
  return W;
}
`;

function findClassEnd(src, open) {
  let depth = 0;
  for (let i = open; i < src.length; i += 1) {
    const c = src[i];
    const n = src[i + 1];
    if (c === '/' && n === '/') { while (i < src.length && src[i] !== '\n') i += 1; continue; }
    if (c === '/' && n === '*') { i = src.indexOf('*/', i + 2) + 1; continue; }
    if (c === "'" || c === '"' || c === '`') {
      const q = c; i += 1;
      while (i < src.length && src[i] !== q) { if (src[i] === '\\') i += 1; i += 1; }
      continue;
    }
    if (c === '{') depth += 1;
    if (c === '}') { depth -= 1; if (depth === 0) return i; }
  }
  throw new Error('unbalanced class');
}

function instrument(code) {
  const fnNames = [...code.matchAll(/^function\s+(\w+)\s*\(/gm)].map((m) => m[1]);
  const classes = [...code.matchAll(/^class\s+(\w+)[^{\n]*\{/gm)].map((m) => ({ name: m[1], open: m.index + m[0].length - 1 }));
  let out = code;
  for (const cls of classes.reverse()) {
    const end = findClassEnd(out, cls.open);
    out = out.slice(0, end + 1) + `\n${cls.name} = __wrapClass(${cls.name}, '${cls.name}');` + out.slice(end + 1);
  }
  const wraps = fnNames.map((n) => `${n} = __wrapFn(${n}, '${n}');`).join('\n');
  return PRELUDE + '\n' + wraps + '\n' + out;
}

const results = {};
for (let i = 0; i < chunks.length; i += 2) {
  const n = Number(chunks[i]);
  if (only && !only.has(n)) continue;
  const m = /```js\n([\s\S]*?)```/.exec(chunks[i + 1]);
  if (!m) { results[n] = { error: 'no js block' }; continue; }
  const records = [];
  const context = vm.createContext({
    require, __emit: (s) => { if (records.length < 4000) records.push(JSON.parse(s)); }, console: { log() {}, error() {} }, process: { argv: [], env: {}, hrtime: process.hrtime },
    setTimeout, clearTimeout, performance,
  });
  try {
    vm.runInContext(instrument(m[1]), context, { timeout: 20000 });
    results[n] = { records };
  } catch (e) {
    results[n] = { records, error: String(e && e.message ? e.message : e).slice(0, 300) };
  }
}
fs.writeFileSync(outFile, JSON.stringify(results));
const total = Object.values(results).reduce((s, r) => s + (r.records ? r.records.length : 0), 0);
const errors = Object.entries(results).filter(([, r]) => r.error).map(([k, r]) => k + ': ' + r.error);
console.log('solutions: ' + Object.keys(results).length + ', recorded calls: ' + total + (errors.length ? '\nerrors:\n' + errors.join('\n') : ''));
