// Turns the JavaScript starter code of a practice problem into a Python stub, so a learner can solve any
// problem in either language. It only translates the SHAPE (function and class headers, comments), never
// the logic: the stub is a signature plus the problem's own TODO comments plus `pass`.
// Names follow one rule, which the Python solution files use too: reverseWithStack -> reverse_with_stack.
// Pure functions, no DOM, so they can be unit-tested in Node.

const PY_KEYWORDS = new Set(['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']);

// camelCase to snake_case. A name that is a Python keyword gets a trailing underscore (from -> from_).
export function snake(name) {
  const s = name
    .replace(/([a-z0-9])([A-Z])/g, '$1_$2')
    .replace(/([A-Z]+)([A-Z][a-z])/g, '$1_$2')
    .toLowerCase();
  return PY_KEYWORDS.has(s) ? s + '_' : s;
}

const LITERALS = { null: 'None', undefined: 'None', true: 'True', false: 'False' };

// "a, b = 2, ...rest" -> "a, b=2, *rest". Destructured parameters become a plain name.
function params(list) {
  const out = [];
  let depth = 0;
  let cur = '';
  const parts = [];
  for (const ch of list) {
    if ('([{'.includes(ch)) depth++;
    if (')]}'.includes(ch)) depth--;
    if (ch === ',' && depth === 0) {
      parts.push(cur);
      cur = '';
    } else cur += ch;
  }
  if (cur.trim()) parts.push(cur);
  parts.forEach((raw, i) => {
    let p = raw.trim();
    if (!p) return;
    if (p.startsWith('...')) return out.push('*' + snake(p.slice(3).trim()));
    if (/^[{[]/.test(p)) return out.push('options' + (i ? i + 1 : ''));
    const eq = p.indexOf('=');
    if (eq < 0) return out.push(snake(p));
    // Only plain literals stay as defaults. [] and {} would be shared between calls in Python, and
    // anything else (new Map(), a call) has no simple Python spelling, so both become None.
    let dflt = p.slice(eq + 1).trim().replace(/\b(null|undefined|true|false)\b/g, (m) => LITERALS[m]);
    if (!/^(-?\d+(\.\d+)?|'[^']*'|"[^"]*"|None|True|False)$/.test(dflt)) dflt = 'None';
    out.push(snake(p.slice(0, eq).trim()) + '=' + dflt);
  });
  return out.join(', ');
}

const ind = (n) => '    '.repeat(n);

// Returns the Python stub for a JavaScript starter, or '' when the starter holds no function or class.
export function pythonStub(js) {
  const lines = String(js).replace(/\r/g, '').split('\n');
  const out = [];
  const stack = []; // open blocks: { kind: 'def' | 'class', methods: number }
  let skip = 0; // depth of a JavaScript block (if, for...) whose lines are not translated
  let inBlockComment = false;
  const depth = () => stack.length;
  const inClass = () => stack.length > 0 && stack[stack.length - 1].kind === 'class';
  let found = false;

  const comment = (text) => out.push(ind(depth()) + (text ? '# ' + text : '#'));

  for (const line of lines) {
    const t = line.trim();
    if (skip > 0) {
      if (/\{\s*$/.test(t)) skip++;
      if (/^\}/.test(t)) skip--;
      continue;
    }
    if (inBlockComment) {
      const end = t.includes('*/');
      const text = t.replace(/\*\/.*$/, '').replace(/^\*+\s?/, '').trim();
      if (text) comment(text);
      if (end) inBlockComment = false;
      continue;
    }
    if (!t) {
      if (out.length && out[out.length - 1] !== '') out.push('');
      continue;
    }
    let m;
    if (t.startsWith('/*')) {
      const end = t.includes('*/');
      const text = t.replace(/^\/\*+\s?/, '').replace(/\*\/.*$/, '').trim();
      if (text) comment(text);
      if (!end) inBlockComment = true;
      continue;
    }
    if (t.startsWith('//')) {
      comment(t.replace(/^\/\/\s?/, ''));
      continue;
    }
    // function name(a, b) { ... }  (also export / async / module.exports-free forms)
    if ((m = /^(?:export\s+)?(?:async\s+)?function\s*\*?\s*(\w+)\s*\((.*)\)\s*\{(.*)$/.exec(t))) {
      found = true;
      out.push(ind(depth()) + 'def ' + snake(m[1]) + '(' + params(m[2]) + '):');
      if (/\}\s*;?\s*$/.test(m[3])) out.push(ind(depth() + 1) + 'pass');
      else stack.push({ kind: 'def', methods: 0 });
      continue;
    }
    if ((m = /^(?:export\s+)?class\s+(\w+)(?:\s+extends\s+([\w.]+))?\s*\{\s*$/.exec(t))) {
      found = true;
      out.push(ind(depth()) + 'class ' + m[1] + (m[2] ? '(' + m[2] + ')' : '') + ':');
      stack.push({ kind: 'class', methods: 0 });
      continue;
    }
    // const name = function (a, b) { ... }
    if ((m = /^(?:export\s+)?(?:const|let|var)\s+(\w+)\s*=\s*(?:async\s+)?function\s*\*?\s*\w*\s*\((.*)\)\s*\{(.*)$/.exec(t))) {
      found = true;
      out.push(ind(depth()) + 'def ' + snake(m[1]) + '(' + params(m[2]) + '):');
      if (/\}\s*;?\s*$/.test(m[3])) out.push(ind(depth() + 1) + 'pass');
      else stack.push({ kind: 'def', methods: 0 });
      continue;
    }
    // const name = (a, b) => { ... }   or   const name = a => expression
    if ((m = /^(?:export\s+)?(?:const|let|var)\s+(\w+)\s*=\s*(?:async\s+)?(?:\(([^)]*)\)|(\w+))\s*=>\s*(\{)?(.*)$/.exec(t))) {
      found = true;
      out.push(ind(depth()) + 'def ' + snake(m[1]) + '(' + params(m[2] !== undefined ? m[2] : m[3]) + '):');
      if (!m[4] || /\}\s*;?\s*$/.test(m[5])) out.push(ind(depth() + 1) + 'pass');
      else stack.push({ kind: 'def', methods: 0 });
      continue;
    }
    if (inClass() && (m = /^(static\s+)?(async\s+)?(get\s+|set\s+)?(constructor|\w+)\s*\((.*)\)\s*\{(.*)$/.exec(t)) && !/^(if|for|while|switch|catch|function)$/.test(m[4])) {
      found = true;
      const cls = stack[stack.length - 1];
      cls.methods++;
      const name = m[4] === 'constructor' ? '__init__' : snake(m[4]);
      const extra = m[1] ? [] : ['self'];
      const list = params(m[5]);
      if (m[1]) out.push(ind(depth()) + '@staticmethod');
      else if (m[3] && m[3].trim() === 'get') out.push(ind(depth()) + '@property');
      else if (m[3] && m[3].trim() === 'set') out.push(ind(depth()) + '@' + name + '.setter');
      out.push(ind(depth()) + 'def ' + name + '(' + extra.concat(list ? [list] : []).join(', ') + '):');
      if (/\}\s*;?\s*$/.test(m[6])) out.push(ind(depth() + 1) + 'pass');
      else stack.push({ kind: 'def', methods: 0 });
      continue;
    }
    if (/^\}/.test(t)) {
      const top = stack.pop();
      if (top && top.kind === 'def') out.push(ind(depth() + 1) + 'pass');
      else if (top && top.kind === 'class' && top.methods === 0) out.push(ind(depth() + 1) + 'pass');
      if (top && !depth()) out.push('');
      continue;
    }
    // Any other JavaScript block opener inside a function: its lines are not translated.
    if (/\{\s*$/.test(t)) {
      if (stack.length) skip = 1;
      continue;
    }
    // Plain statements (return null; let x = ...) are dropped: the learner writes the logic.
  }
  if (!found) return '';
  while (stack.length) {
    const top = stack.pop();
    out.push(ind(depth() + 1) + 'pass');
    if (top.kind === 'class' && top.methods === 0) out.push('');
  }
  return (
    '# Python stub: the same problem and the same idea. Names are snake_case (reverseWithStack -> reverse_with_stack).\n' +
    out.join('\n').replace(/\n{3,}/g, '\n\n').replace(/\s+$/, '') +
    '\n'
  );
}
