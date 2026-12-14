// The code that runs INSIDE the Web Worker. It is turned into text with Function.prototype.toString()
// and loaded from a Blob URL, so it must not reference anything outside this function.
// It provides: console capture, a Node-style inspect(), process basics, and a small
// require() with assert / assert/strict / util.
export function workerMain() {
  'use strict';
  const realSetTimeout = self.setTimeout.bind(self);
  const realClearTimeout = self.clearTimeout.bind(self);
  const realSetInterval = self.setInterval.bind(self);
  const realClearInterval = self.clearInterval.bind(self);
  const post = (m) => self.postMessage(m);

  // ---------- output ----------
  const MAX_LINES = 1000;
  let lineCount = 0;
  let truncated = false;
  let indent = '';
  let hadError = false;
  let partial = '';

  function emit(level, text) {
    if (lineCount >= MAX_LINES) {
      if (!truncated) {
        truncated = true;
        post({ t: 'out', level: 'warn', text: '... output truncated after ' + MAX_LINES + ' lines' });
      }
      return;
    }
    lineCount++;
    if (indent) text = text.split('\n').map((l) => indent + l).join('\n');
    post({ t: 'out', level, text });
  }

  function flushPartial() {
    if (partial) {
      emit('log', partial);
      partial = '';
    }
  }

  // ---------- inspect (a compact take on Node's util.inspect) ----------
  const IDENT = /^[a-zA-Z_$][a-zA-Z_$0-9]*$/;

  function quote(str) {
    let q = "'";
    if (str.includes("'")) {
      if (!str.includes('"')) q = '"';
      else if (!str.includes('`') && !str.includes('${')) q = '`';
    }
    const esc = str
      .replace(/\\/g, '\\\\')
      .replace(/\n/g, '\\n')
      .replace(/\r/g, '\\r')
      .replace(/\t/g, '\\t')
      .replace(/[\u0000-\u001f]/g, (c) => '\\x' + c.charCodeAt(0).toString(16).padStart(2, '0'));
    return q + (q === "'" ? esc.replace(/'/g, "\\'") : esc) + q;
  }

  function fmtNumber(n) {
    return Object.is(n, -0) ? '-0' : String(n);
  }

  function fmtPrimitive(v) {
    switch (typeof v) {
      case 'string':
        return quote(v);
      case 'number':
        return fmtNumber(v);
      case 'bigint':
        return v + 'n';
      case 'boolean':
        return String(v);
      case 'undefined':
        return 'undefined';
      case 'symbol':
        return v.toString();
      default:
        return String(v);
    }
  }

  function getCtorName(obj) {
    let o = obj;
    while (o) {
      const d = Object.getOwnPropertyDescriptor(o, 'constructor');
      if (d && typeof d.value === 'function' && d.value.name) return d.value.name;
      o = Object.getPrototypeOf(o);
    }
    return null;
  }

  function fnBase(fn) {
    const src = Function.prototype.toString.call(fn);
    if (/^class[\s{]/.test(src)) {
      const parent = Object.getPrototypeOf(fn);
      const ext = parent && parent.name ? ' extends ' + parent.name : '';
      return '[class ' + (fn.name || '(anonymous)') + ext + ']';
    }
    let type = 'Function';
    const tag = Object.prototype.toString.call(fn).slice(8, -1);
    if (tag === 'AsyncFunction') type = 'AsyncFunction';
    else if (tag === 'GeneratorFunction') type = 'GeneratorFunction';
    else if (tag === 'AsyncGeneratorFunction') type = 'AsyncGeneratorFunction';
    return '[' + type + (fn.name ? ': ' + fn.name : ' (anonymous)') + ']';
  }

  function groupArrayElements(ctx, output, value) {
    let totalLength = 0;
    let maxLength = 0;
    let i = 0;
    let outputLength = output.length;
    if (ctx.extraItems) outputLength--;
    const separatorSpace = 2;
    const dataLen = new Array(outputLength);
    for (; i < outputLength; i++) {
      const len = output[i].length;
      dataLen[i] = len;
      totalLength += len + separatorSpace;
      if (maxLength < len) maxLength = len;
    }
    const actualMax = maxLength + separatorSpace;
    if (actualMax * 3 + ctx.indentationLvl < ctx.breakLength && (totalLength / actualMax > 5 || maxLength <= 6)) {
      const averageBias = Math.sqrt(actualMax - totalLength / output.length);
      const biasedMax = Math.max(actualMax - 3 - averageBias, 1);
      const columns = Math.min(
        Math.round(Math.sqrt(2.5 * biasedMax * outputLength) / biasedMax),
        Math.floor((ctx.breakLength - ctx.indentationLvl) / actualMax),
        ctx.compact * 4,
        15
      );
      if (columns <= 1) return output;
      const tmp = [];
      const maxLineLength = [];
      for (let c = 0; c < columns; c++) {
        let lineLength = 0;
        for (let j = c; j < output.length; j += columns) {
          if (dataLen[j] > lineLength) lineLength = dataLen[j];
        }
        maxLineLength.push(lineLength + separatorSpace);
      }
      let padStart = true;
      if (value !== undefined) {
        for (let k = 0; k < output.length; k++) {
          if (typeof value[k] !== 'number' && typeof value[k] !== 'bigint') {
            padStart = false;
            break;
          }
        }
      }
      for (let r = 0; r < outputLength; r += columns) {
        const max = Math.min(r + columns, outputLength);
        let str = '';
        let j = r;
        for (; j < max - 1; j++) {
          const cell = output[j] + ', ';
          str += padStart ? cell.padStart(maxLineLength[j - r]) : cell.padEnd(maxLineLength[j - r]);
        }
        if (padStart) str += output[j].padStart(maxLineLength[j - r] - separatorSpace);
        else str += output[j];
        tmp.push(str);
      }
      if (ctx.extraItems) tmp.push(output[outputLength]);
      output = tmp;
    }
    return output;
  }

  function reduceToSingleString(ctx, output, base, braces, isArrayLike, level, value) {
    const entries = output.length;
    if (isArrayLike && entries > 6) output = groupArrayElements(ctx, output, value);
    if (ctx.currentDepth - level < ctx.compact && entries === output.length) {
      const start = output.length + ctx.indentationLvl + braces[0].length + base.length + 10;
      let total = output.length + start;
      let multiline = false;
      for (let i = 0; i < output.length; i++) {
        total += output[i].length;
        if (output[i].includes('\n')) multiline = true;
      }
      if (total <= ctx.breakLength && !multiline) {
        return (base ? base + ' ' : '') + braces[0] + ' ' + output.join(', ') + ' ' + braces[1];
      }
    }
    const ind = '\n' + ' '.repeat(ctx.indentationLvl);
    return (base ? base + ' ' : '') + braces[0] + ind + '  ' + output.join(',' + ind + '  ') + ind + braces[1];
  }

  function fmtValue(ctx, v, level) {
    if (v === null) return 'null';
    if (typeof v !== 'object' && typeof v !== 'function') return fmtPrimitive(v);
    if (ctx.seen.includes(v)) {
      let idx = ctx.circular.get(v);
      if (idx === undefined) {
        idx = ctx.circular.size + 1;
        ctx.circular.set(v, idx);
      }
      return '[Circular *' + idx + ']';
    }
    return fmtRaw(ctx, v, level);
  }

  function ownKeys(v, isArr) {
    let keys = Object.keys(v);
    if (isArr) keys = keys.filter((k) => !/^(0|[1-9]\d*)$/.test(k));
    const syms = Object.getOwnPropertySymbols(v).filter((s) => Object.prototype.propertyIsEnumerable.call(v, s));
    return keys.concat(syms);
  }

  function fmtProp(ctx, obj, key, level, arrayItem) {
    const desc = Object.getOwnPropertyDescriptor(obj, key) || { value: obj[key], enumerable: true };
    let str;
    if (desc.value !== undefined || !(desc.get || desc.set)) {
      ctx.indentationLvl += 2;
      str = fmtValue(ctx, desc.value, level + 1);
      ctx.indentationLvl -= 2;
    } else if (desc.get) {
      str = desc.set ? '[Getter/Setter]' : '[Getter]';
    } else {
      str = '[Setter]';
    }
    if (arrayItem) return str;
    let name;
    if (typeof key === 'symbol') name = '[' + key.toString() + ']';
    else if (IDENT.test(key)) name = key;
    else name = quote(key);
    return name + ': ' + str;
  }

  function fmtRaw(ctx, v, level) {
    const ctor = getCtorName(v);
    const tag = Object.prototype.toString.call(v).slice(8, -1);
    let braces = ['{', '}'];
    let base = '';
    let output = [];
    let keys;
    let isArrayLike = false;
    let prefix = '';
    const nullProto = Object.getPrototypeOf(v) === null;
    const typeName = ctor || (nullProto ? '[' + tag + ': null prototype]' : tag);

    // user supplied formatter
    const custom = v[Symbol.for('nodejs.util.inspect.custom')];
    if (typeof custom === 'function' && custom !== inspect) {
      const r = custom.call(v, ctx.depth - level, { depth: ctx.depth }, inspect);
      if (r !== v) return typeof r === 'string' ? r : fmtValue(ctx, r, level);
    }

    if (Array.isArray(v)) {
      isArrayLike = true;
      prefix = ctor !== 'Array' ? typeName + '(' + v.length + ') ' : '';
      braces = [prefix + '[', ']'];
      keys = ownKeys(v, true);
      if (v.length === 0 && keys.length === 0) return braces[0] + ']';
    } else if (v instanceof Set) {
      keys = ownKeys(v, false);
      braces = [typeName + '(' + v.size + ') {', '}'];
      if (v.size === 0 && keys.length === 0) return braces[0] + '}';
    } else if (v instanceof Map) {
      keys = ownKeys(v, false);
      braces = [typeName + '(' + v.size + ') {', '}'];
      if (v.size === 0 && keys.length === 0) return braces[0] + '}';
    } else if (ArrayBuffer.isView(v) && !(v instanceof DataView)) {
      isArrayLike = true;
      keys = ownKeys(v, true);
      braces = [typeName + '(' + v.length + ') [', ']'];
      if (v.length === 0 && keys.length === 0) return braces[0] + ']';
    } else if (typeof v === 'function') {
      base = fnBase(v);
      keys = ownKeys(v, false);
      if (!keys.length) return base;
    } else if (v instanceof RegExp) {
      base = RegExp.prototype.toString.call(v);
      keys = ownKeys(v, false);
      if (!keys.length) return base;
    } else if (v instanceof Date) {
      base = isNaN(v.getTime()) ? 'Invalid Date' : Date.prototype.toISOString.call(v);
      keys = ownKeys(v, false);
      if (!keys.length) return base;
    } else if (v instanceof Error) {
      const nm = v.name && v.name !== 'Error' ? v.name : ctor || 'Error';
      base = nm + (v.message ? ': ' + v.message : '');
      keys = ownKeys(v, false).filter((k) => k !== 'stack' && k !== 'message');
      if (level > 0 || keys.length) base = '[' + base + ']';
      if (!keys.length) return base;
    } else if (v instanceof WeakMap || v instanceof WeakSet) {
      return typeName + ' { <items unknown> }';
    } else if (v instanceof Promise) {
      braces = ['Promise {', '}'];
      output.push('<pending>');
      keys = ownKeys(v, false);
    } else if (tag === 'Number' || tag === 'String' || tag === 'Boolean' || tag === 'BigInt' || tag === 'Symbol') {
      base = '[' + tag + ': ' + fmtPrimitive(v.valueOf()) + ']';
      keys = ownKeys(v, false).filter((k) => !(tag === 'String' && /^\d+$/.test(k)));
      if (!keys.length) return base;
    } else {
      keys = ownKeys(v, false);
      const sTag = v[Symbol.toStringTag];
      let name = typeName;
      if (typeof sTag === 'string' && sTag && sTag !== ctor) name += ' [' + sTag + ']';
      if (name === 'Object') {
        if (!keys.length) return '{}';
      } else {
        braces[0] = name + ' {';
        if (!keys.length) return name + ' {}';
      }
    }

    if (level > ctx.depth) {
      const n = ctor || tag;
      return Array.isArray(v) ? '[Array]' : '[' + n + ']';
    }

    ctx.seen.push(v);
    ctx.currentDepth = level;
    ctx.extraItems = false;
    let extra = false;

    if (Array.isArray(v)) {
      const max = Math.min(100, v.length);
      let i = 0;
      let shown = 0;
      while (i < v.length && shown < max) {
        if (!(i in v)) {
          let j = i;
          while (j < v.length && !(j in v)) j++;
          const holes = j - i;
          output.push('<' + holes + ' empty item' + (holes > 1 ? 's' : '') + '>');
          i = j;
        } else {
          output.push(fmtProp(ctx, v, i, level, true));
          i++;
        }
        shown++;
      }
      if (i < v.length) {
        const rest = v.length - i;
        output.push('... ' + rest + ' more item' + (rest > 1 ? 's' : ''));
        extra = true;
      }
    } else if (ArrayBuffer.isView(v) && !(v instanceof DataView)) {
      const max = Math.min(100, v.length);
      for (let i = 0; i < max; i++) output.push(fmtPrimitive(v[i]));
      if (v.length > max) {
        output.push('... ' + (v.length - max) + ' more item' + (v.length - max > 1 ? 's' : ''));
        extra = true;
      }
    } else if (v instanceof Set) {
      ctx.indentationLvl += 2;
      for (const item of v) output.push(fmtValue(ctx, item, level + 1));
      ctx.indentationLvl -= 2;
    } else if (v instanceof Map) {
      ctx.indentationLvl += 2;
      for (const [k, val] of v) output.push(fmtValue(ctx, k, level + 1) + ' => ' + fmtValue(ctx, val, level + 1));
      ctx.indentationLvl -= 2;
    }
    ctx.extraItems = extra;
    for (const key of keys) output.push(fmtProp(ctx, v, key, level, false));
    ctx.seen.pop();

    const ref = ctx.circular.get(v);
    if (ref !== undefined) {
      const r = '<ref *' + ref + '>';
      if (base) base = r + ' ' + base;
      else braces[0] = r + ' ' + braces[0];
    }
    ctx.extraItems = extra;
    return reduceToSingleString(ctx, output, base, braces, isArrayLike, level, isArrayLike ? v : undefined);
  }

  function inspect(value, opts) {
    const o = opts && typeof opts === 'object' ? opts : {};
    const ctx = {
      depth: o.depth === null || o.depth === Infinity ? Infinity : typeof o.depth === 'number' ? o.depth : 2,
      breakLength: typeof o.breakLength === 'number' ? o.breakLength : 80,
      compact: o.compact === false ? 0 : typeof o.compact === 'number' ? o.compact : 3,
      seen: [],
      circular: new Map(),
      indentationLvl: 0,
      currentDepth: 0,
      extraItems: false,
    };
    return fmtValue(ctx, value, 0);
  }
  inspect.custom = Symbol.for('nodejs.util.inspect.custom');

  function format(...args) {
    let i = 0;
    let out = '';
    const first = args[0];
    if (typeof first === 'string') {
      i = 1;
      let last = 0;
      for (let p = 0; p < first.length - 1; p++) {
        if (first.charCodeAt(p) !== 37) continue; // %
        const c = first[p + 1];
        let rep;
        if (c === '%') {
          out += first.slice(last, p) + '%';
          last = p + 2;
          p++;
          continue;
        }
        if (i >= args.length) continue;
        const a = args[i];
        if (c === 's') rep = typeof a === 'string' ? a : typeof a === 'object' && a !== null ? inspect(a, { depth: 0 }) : typeof a === 'number' ? fmtNumber(a) : typeof a === 'bigint' ? a + 'n' : typeof a === 'symbol' ? a.toString() : String(a);
        else if (c === 'd') rep = typeof a === 'bigint' ? a + 'n' : typeof a === 'object' && a !== null ? 'NaN' : fmtNumber(Number(a));
        else if (c === 'i') rep = typeof a === 'bigint' ? a + 'n' : fmtNumber(parseInt(a, 10));
        else if (c === 'f') rep = fmtNumber(parseFloat(a));
        else if (c === 'j') {
          try {
            rep = JSON.stringify(a);
          } catch (e) {
            rep = '[Circular]';
          }
        } else if (c === 'o' || c === 'O') rep = inspect(a, c === 'o' ? { depth: 4 } : {});
        else continue;
        out += first.slice(last, p) + rep;
        last = p + 2;
        p++;
        i++;
      }
      out += first.slice(last);
    }
    for (; i < args.length; i++) {
      if (out || i > 0) out += ' ';
      out += typeof args[i] === 'string' ? args[i] : inspect(args[i]);
    }
    return out;
  }

  // ---------- console ----------
  const counts = {};
  const timers = {};
  function table(data, columns) {
    if (data === null || typeof data !== 'object') return consoleObj.log(data);
    const rows = [];
    const cols = [];
    const addCol = (c) => {
      if (!cols.includes(c)) cols.push(c);
    };
    let hasValues = false;
    const cell = (x) => inspect(x, { depth: 0, breakLength: Infinity });
    const entries = data instanceof Map ? Array.from(data.entries()).map(([k, v], i) => [String(i), v]) : data instanceof Set ? Array.from(data).map((v, i) => [String(i), v]) : Object.keys(data).map((k) => [k, data[k]]);
    for (const [k, val] of entries) {
      const row = { key: k, cells: {}, value: undefined, hasValue: false };
      if (val !== null && typeof val === 'object') {
        for (const c of Object.keys(val)) {
          if (!columns || columns.includes(c)) {
            addCol(c);
            row.cells[c] = cell(val[c]);
          }
        }
      } else {
        row.hasValue = true;
        row.value = cell(val);
        hasValues = true;
      }
      rows.push(row);
    }
    const head = ['(index)'].concat(columns || cols);
    if (hasValues) head.push('Values');
    const body = rows.map((r) => {
      const line = [r.key];
      for (const c of columns || cols) line.push(r.cells[c] === undefined ? '' : r.cells[c]);
      if (hasValues) line.push(r.hasValue ? r.value : '');
      return line;
    });
    const widths = head.map((h, i) => Math.max(h.length, ...body.map((l) => l[i].length)) + 2);
    const sep = (l, m, r) => l + widths.map((w) => '─'.repeat(w)).join(m) + r;
    const fmtRow = (line) => '│' + line.map((c, i) => ' ' + c.padEnd(widths[i] - 1)).join('│') + '│';
    emit('log', [sep('┌', '┬', '┐'), fmtRow(head), sep('├', '┼', '┤')].concat(body.map(fmtRow), [sep('└', '┴', '┘')]).join('\n'));
  }

  const consoleObj = {
    log: (...a) => (flushPartial(), emit('log', format(...a))),
    info: (...a) => (flushPartial(), emit('info', format(...a))),
    debug: (...a) => (flushPartial(), emit('log', format(...a))),
    warn: (...a) => (flushPartial(), emit('warn', format(...a))),
    error: (...a) => (flushPartial(), emit('error', format(...a))),
    trace: (...a) => emit('error', 'Trace' + (a.length ? ': ' + format(...a) : '')),
    dir: (v, o) => emit('log', inspect(v, o)),
    table: (d, c) => (flushPartial(), table(d, c)),
    assert: (c, ...a) => {
      if (!c) emit('error', 'Assertion failed' + (a.length ? ': ' + format(...a) : ''));
    },
    group: (...a) => {
      if (a.length) emit('log', format(...a));
      indent += '  ';
    },
    groupEnd: () => {
      indent = indent.slice(2);
    },
    count: (l = 'default') => {
      counts[l] = (counts[l] || 0) + 1;
      emit('log', l + ': ' + counts[l]);
    },
    countReset: (l = 'default') => {
      counts[l] = 0;
    },
    time: (l = 'default') => {
      timers[l] = performance.now();
    },
    timeEnd: (l = 'default') => {
      if (l in timers) {
        emit('log', l + ': ' + (performance.now() - timers[l]).toFixed(3) + 'ms');
        delete timers[l];
      }
    },
    timeLog: (l = 'default') => {
      if (l in timers) emit('log', l + ': ' + (performance.now() - timers[l]).toFixed(3) + 'ms');
    },
  };
  consoleObj.groupCollapsed = consoleObj.group;
  Object.defineProperty(self, 'console', { value: consoleObj, writable: true, configurable: true });

  // ---------- deep equality ----------
  function isDeepEqual(a, b, memo) {
    if (Object.is(a, b)) return true;
    if (typeof a !== 'object' || typeof b !== 'object' || a === null || b === null) return false;
    if (Object.getPrototypeOf(a) !== Object.getPrototypeOf(b)) return false;
    const tag = Object.prototype.toString.call(a);
    if (tag !== Object.prototype.toString.call(b)) return false;
    memo = memo || [];
    for (const pair of memo) if (pair[0] === a && pair[1] === b) return true;
    memo.push([a, b]);
    if (Array.isArray(a) && a.length !== b.length) return false;
    if (a instanceof Date) {
      if (!Object.is(a.getTime(), b.getTime())) return false;
    } else if (a instanceof RegExp) {
      if (String(a) !== String(b) || a.lastIndex !== b.lastIndex) return false;
    } else if (a instanceof Error) {
      if (a.message !== b.message || a.name !== b.name) return false;
    } else if (tag === '[object Number]' || tag === '[object String]' || tag === '[object Boolean]') {
      if (!Object.is(a.valueOf(), b.valueOf())) return false;
    } else if (ArrayBuffer.isView(a)) {
      if (a.length !== b.length) return false;
      for (let i = 0; i < a.length; i++) if (!Object.is(a[i], b[i])) return false;
    }
    if (a instanceof Set) {
      if (a.size !== b.size) return false;
      const unmatched = Array.from(b);
      for (const v of a) {
        if (b.has(v)) {
          const k = unmatched.indexOf(v);
          if (k >= 0) unmatched.splice(k, 1);
          continue;
        }
        if (v === null || typeof v !== 'object') return false;
        const k = unmatched.findIndex((u) => u !== null && typeof u === 'object' && isDeepEqual(v, u, memo));
        if (k < 0) return false;
        unmatched.splice(k, 1);
      }
    } else if (a instanceof Map) {
      if (a.size !== b.size) return false;
      const unmatched = Array.from(b.entries());
      for (const [k, v] of a) {
        if (b.has(k)) {
          if (!isDeepEqual(v, b.get(k), memo)) return false;
          const idx = unmatched.findIndex((e) => Object.is(e[0], k));
          if (idx >= 0) unmatched.splice(idx, 1);
          continue;
        }
        if (k === null || typeof k !== 'object') return false;
        const idx = unmatched.findIndex((e) => e[0] !== null && typeof e[0] === 'object' && isDeepEqual(k, e[0], memo) && isDeepEqual(v, e[1], memo));
        if (idx < 0) return false;
        unmatched.splice(idx, 1);
      }
    }
    const ka = ownKeys(a, ArrayBuffer.isView(a));
    const kb = ownKeys(b, ArrayBuffer.isView(b));
    if (ka.length !== kb.length) return false;
    for (const k of ka) {
      if (!Object.prototype.hasOwnProperty.call(b, k) || !Object.prototype.propertyIsEnumerable.call(b, k)) return false;
      if (!isDeepEqual(a[k], b[k], memo)) return false;
    }
    return true;
  }

  // ---------- assert ----------
  class AssertionError extends Error {
    constructor(o) {
      super(o.message);
      this.name = 'AssertionError';
      this.code = 'ERR_ASSERTION';
      this.actual = o.actual;
      this.expected = o.expected;
      this.operator = o.operator;
      this.generatedMessage = !o.userMessage;
    }
  }

  function fail(userMessage, defaultMessage, actual, expected, operator) {
    if (userMessage instanceof Error) throw userMessage;
    throw new AssertionError({
      message: userMessage !== undefined ? String(userMessage) : defaultMessage,
      actual,
      expected,
      operator,
      userMessage: userMessage !== undefined,
    });
  }

  const sideBySide = (a, b) => {
    const lines = (s, p) => s.split('\n').map((l) => p + l).join('\n');
    return '+ actual - expected\n\n' + lines(inspect(a, { depth: 8 }), '+ ') + '\n' + lines(inspect(b, { depth: 8 }), '- ');
  };

  function assert(value, message) {
    if (arguments.length === 0) fail(undefined, 'No value argument passed to `assert.ok()`', undefined, true, '==');
    if (!value) fail(message, 'The expression evaluated to a falsy value:\n\n  assert.ok(' + inspect(value) + ')\n', value, true, '==');
  }
  assert.ok = assert;
  assert.AssertionError = AssertionError;
  assert.fail = (message) => fail(message === undefined ? 'Failed' : message, 'Failed', undefined, undefined, 'fail');
  assert.equal = assert.strictEqual = (a, b, message) => {
    if (!Object.is(a, b)) fail(message, 'Expected values to be strictly equal:\n\n' + inspect(a) + ' !== ' + inspect(b) + '\n', a, b, 'strictEqual');
  };
  assert.notEqual = assert.notStrictEqual = (a, b, message) => {
    if (Object.is(a, b)) fail(message, 'Expected "actual" to be strictly unequal to: ' + inspect(b), a, b, 'notStrictEqual');
  };
  assert.deepEqual = assert.deepStrictEqual = (a, b, message) => {
    if (!isDeepEqual(a, b)) fail(message, 'Expected values to be strictly deep-equal:\n' + sideBySide(a, b), a, b, 'deepStrictEqual');
  };
  assert.notDeepEqual = assert.notDeepStrictEqual = (a, b, message) => {
    if (isDeepEqual(a, b)) fail(message, 'Expected "actual" not to be strictly deep-equal to: ' + inspect(b, { depth: 8 }), a, b, 'notDeepStrictEqual');
  };
  assert.match = (s, re, message) => {
    if (typeof s !== 'string' || !re.test(s)) fail(message, 'The input did not match the regular expression ' + inspect(re) + '. Input:\n\n' + inspect(s) + '\n', s, re, 'match');
  };
  assert.doesNotMatch = (s, re, message) => {
    if (typeof s === 'string' && re.test(s)) fail(message, 'The input was expected to not match the regular expression ' + inspect(re) + '. Input:\n\n' + inspect(s) + '\n', s, re, 'doesNotMatch');
  };
  assert.ifError = (v) => {
    if (v !== null && v !== undefined) throw v instanceof Error ? v : new AssertionError({ message: 'ifError got unwanted exception: ' + inspect(v), actual: v, expected: null, operator: 'ifError' });
  };

  function matchesExpected(err, expected, message) {
    if (expected === undefined) return;
    if (typeof expected === 'function') {
      if (expected.prototype !== undefined && err instanceof expected) return;
      if (expected === Error || Error.isPrototypeOf(expected)) {
        fail(message, 'The error is expected to be an instance of "' + expected.name + '". Received "' + (err && err.constructor ? err.constructor.name : typeof err) + '"\n\nError message:\n\n' + (err && err.message), err, expected, 'throws');
      }
      if (expected.call({}, err) !== true) fail(message, 'The ' + (expected.name ? '"' + expected.name + '" ' : '') + 'validation function is expected to return "true". Received ' + inspect(expected.call({}, err)) + '\n\nCaught error:\n\n' + err, err, expected, 'throws');
      return;
    }
    if (expected instanceof RegExp) {
      if (!expected.test(String(err))) fail(message, 'The input did not match the regular expression ' + inspect(expected) + '. Input:\n\n' + inspect(String(err)) + '\n', err, expected, 'throws');
      return;
    }
    if (typeof expected === 'object' && expected !== null) {
      for (const key of Object.keys(expected)) {
        const want = expected[key];
        const got = err == null ? undefined : err[key];
        const ok = want instanceof RegExp && typeof got === 'string' ? want.test(got) : isDeepEqual(got, want);
        if (!ok) fail(message, 'Expected values to be strictly deep-equal:\n' + sideBySide(got, want) + '\n(checking property "' + key + '" of the thrown error)', err, expected, 'throws');
      }
    }
  }
  assert.throws = (fn, expected, message) => {
    if (typeof expected === 'string') {
      message = expected;
      expected = undefined;
    }
    let threw = false;
    let err;
    try {
      fn();
    } catch (e) {
      threw = true;
      err = e;
    }
    if (!threw) {
      const name = expected && expected.name ? ' (' + expected.name + ')' : '';
      fail(message, 'Missing expected exception' + name + '.', undefined, expected, 'throws');
    }
    matchesExpected(err, expected, message);
  };
  assert.doesNotThrow = (fn, expected, message) => {
    try {
      fn();
    } catch (e) {
      fail(typeof expected === 'string' ? expected : message, 'Got unwanted exception.\nActual message: "' + (e && e.message) + '"', e, expected, 'doesNotThrow');
    }
  };
  assert.rejects = async (p, expected, message) => {
    let threw = false;
    let err;
    try {
      await (typeof p === 'function' ? p() : p);
    } catch (e) {
      threw = true;
      err = e;
    }
    if (!threw) fail(typeof expected === 'string' ? expected : message, 'Missing expected rejection.', undefined, expected, 'rejects');
    if (typeof expected !== 'string') matchesExpected(err, expected, message);
  };
  assert.doesNotReject = async (p, expected, message) => {
    try {
      await (typeof p === 'function' ? p() : p);
    } catch (e) {
      fail(typeof expected === 'string' ? expected : message, 'Got unwanted rejection.\nActual message: "' + (e && e.message) + '"', e, expected, 'doesNotReject');
    }
  };
  assert.strict = assert;

  // ---------- util ----------
  const util = {
    inspect,
    format,
    isDeepStrictEqual: (a, b) => isDeepEqual(a, b),
    promisify: (fn) => (...args) => new Promise((res, rej) => fn(...args, (err, val) => (err ? rej(err) : res(val)))),
    inherits: (c, s) => {
      Object.setPrototypeOf(c.prototype, s.prototype);
    },
    types: {
      isDate: (x) => x instanceof Date,
      isRegExp: (x) => x instanceof RegExp,
      isMap: (x) => x instanceof Map,
      isSet: (x) => x instanceof Set,
      isPromise: (x) => x instanceof Promise,
    },
  };

  // ---------- process ----------
  class ExitSignal {
    constructor(code) {
      this.code = code;
    }
  }
  const stdoutWrite = (s) => {
    partial += String(s);
    const parts = partial.split('\n');
    partial = parts.pop();
    for (const p of parts) emit('log', p);
    return true;
  };
  const processObj = {
    argv: ['node', '/script.js'],
    env: {},
    platform: 'browser',
    version: 'v20.0.0',
    versions: { node: '20.0.0' },
    pid: 1,
    exitCode: undefined,
    cwd: () => '/',
    uptime: () => performance.now() / 1000,
    nextTick: (fn, ...a) => queueMicrotask(() => fn(...a)),
    stdout: { write: stdoutWrite, isTTY: false, columns: 80 },
    stderr: {
      write: (s) => {
        emit('error', String(s).replace(/\n$/, ''));
        return true;
      },
    },
    stdin: { on() {}, once() {}, setEncoding() {}, resume() {}, pause() {} },
    hrtime: Object.assign(
      (prev) => {
        const t = performance.now();
        const s = Math.floor(t / 1000);
        const n = Math.round((t % 1000) * 1e6);
        return prev ? [s - prev[0], n - prev[1]] : [s, n];
      },
      { bigint: () => BigInt(Math.round(performance.now() * 1e6)) }
    ),
    memoryUsage: () => ({ rss: 0, heapTotal: 0, heapUsed: 0, external: 0 }),
    exit: (code) => {
      throw new ExitSignal(code);
    },
    on() {
      return processObj;
    },
  };
  Object.defineProperty(self, 'process', { value: processObj, writable: true, configurable: true });
  self.assert = assert;

  // ---------- require ----------
  const modules = {
    assert,
    'assert/strict': assert,
    util,
  };
  function requireShim(name) {
    const key = String(name).replace(/^node:/, '');
    if (Object.prototype.hasOwnProperty.call(modules, key)) return modules[key];
    const err = new Error("Cannot find module '" + name + "'. The in-browser runner only supports 'assert', 'assert/strict' and 'util'. Run this one with Node on your computer.");
    err.code = 'MODULE_NOT_FOUND';
    throw err;
  }

  // ---------- timers (tracked so we know when async work is finished) ----------
  const pendingTimers = new Set();
  let finished = false;
  self.setTimeout = (fn, ms, ...args) => {
    if (typeof fn !== 'function') return 0;
    const id = realSetTimeout(() => {
      pendingTimers.delete(id);
      try {
        fn(...args);
      } catch (e) {
        uncaught(e);
      }
    }, ms);
    pendingTimers.add(id);
    return id;
  };
  self.clearTimeout = (id) => {
    pendingTimers.delete(id);
    realClearTimeout(id);
  };
  self.setInterval = (fn, ms, ...args) => {
    if (typeof fn !== 'function') return 0;
    const id = realSetInterval(() => {
      try {
        fn(...args);
      } catch (e) {
        uncaught(e);
      }
    }, ms);
    pendingTimers.add(id);
    return id;
  };
  self.clearInterval = (id) => {
    pendingTimers.delete(id);
    realClearInterval(id);
  };
  self.setImmediate = (fn, ...a) => self.setTimeout(fn, 0, ...a);
  self.clearImmediate = self.clearTimeout;

  // ---------- running ----------
  // The learner's code is compiled with the AsyncFunction constructor, which puts a few header lines
  // above it. A "//# sourceURL" marker makes its stack frames easy to recognise, and a probe run
  // measures how many lines the header adds so reported line numbers match the learner's code.
  const SOURCE_URL = 'learner-code.js';
  const FRAME_RE = /learner-code\.js:(\d+):(\d+)/;
  try {
    Error.stackTraceLimit = 60;
  } catch (e) {
    /* ignore */
  }

  function frameName(raw) {
    let m = /^\s*at\s+(?:async\s+)?(?:new\s+)?(.*?)\s+\(/.exec(raw); // V8
    let name = m ? m[1] : '';
    if (!m) {
      m = /^\s*([^@\s]*)@/.exec(raw); // Firefox and Safari
      name = m ? m[1] : '';
    }
    name = name.replace(/^Object\./, '');
    if (/^(eval|anonymous|AsyncFunction|Object\.<anonymous>|<anonymous>|global code|eval code)$/.test(name)) name = '';
    return name;
  }

  function userFrames(stack, lineOffset) {
    const frames = [];
    if (typeof stack !== 'string') return frames;
    for (const raw of stack.split('\n')) {
      const m = FRAME_RE.exec(raw);
      if (!m) continue;
      const line = Number(m[1]) - lineOffset;
      if (line < 1) continue;
      frames.push({ fn: frameName(raw), line, col: Number(m[2]) });
    }
    return frames;
  }

  function describeError(e, lineOffset) {
    if (!(e instanceof Error)) {
      return { thrown: true, text: 'Uncaught ' + inspect(e), frames: [] };
    }
    const info = {
      name: String(e.name || 'Error'),
      code: typeof e.code === 'string' && e.code.startsWith('ERR_') ? e.code : undefined,
      message: String(e.message),
      frames: userFrames(e.stack, lineOffset),
    };
    if (e instanceof AssertionError) {
      const msg = info.message;
      const nl = msg.indexOf('\n');
      const op = e.operator;
      const a = { operator: op, rows: false, actual: '', expected: '', detail: '' };
      if (e.generatedMessage) {
        info.message = (nl >= 0 ? msg.slice(0, nl) : msg).replace(/:\s*$/, '');
        a.detail = nl >= 0 ? msg.slice(nl + 1).replace(/^\s+|\s+$/g, '') : '';
      }
      if (op === 'strictEqual') {
        a.rows = true;
        a.actual = inspect(e.actual, { depth: 8 });
        a.expected = inspect(e.expected, { depth: 8 });
        a.detail = '';
      } else if (op === '==' && e.expected === true) {
        a.rows = true;
        a.actual = inspect(e.actual, { depth: 8 });
        a.expected = 'a truthy value';
        a.detail = '';
      } else if (op === 'deepStrictEqual') {
        a.detail = sideBySide(e.actual, e.expected);
      }
      info.assertion = a;
    }
    return info;
  }

  let lineOffset = 2;
  let startedAt = 0;

  function finish(extra) {
    if (finished) return;
    finished = true;
    flushPartial();
    const code = processObj.exitCode;
    post(Object.assign({ t: 'done', hadError, exitCode: typeof code === 'number' ? code : undefined, ms: startedAt ? performance.now() - startedAt : 0 }, extra));
    self.close();
  }

  function uncaught(e, extra) {
    if (finished) return;
    if (e instanceof ExitSignal) {
      if (typeof e.code === 'number') processObj.exitCode = e.code;
      post({ t: 'exit', code: typeof processObj.exitCode === 'number' ? processObj.exitCode : 0 });
      finish();
      return;
    }
    flushPartial();
    hadError = true;
    let info;
    try {
      info = describeError(e, lineOffset);
    } catch (err) {
      info = { thrown: true, text: 'Uncaught error', frames: [] };
    }
    if (extra && extra.syntax) info.syntax = true;
    post({ t: 'error', error: info });
    finish();
  }

  self.addEventListener('unhandledrejection', (ev) => {
    ev.preventDefault();
    uncaught(ev.reason);
  });
  self.addEventListener('error', (ev) => {
    ev.preventDefault();
    uncaught(ev.error || new Error(ev.message));
  });

  const sleep = (ms) => new Promise((r) => realSetTimeout(r, ms));
  const AsyncFunction = Object.getPrototypeOf(async function () {}).constructor;
  const PARAMS = ['require', 'module', 'exports', '__filename', '__dirname'];

  async function calibrate() {
    try {
      const probe = new AsyncFunction(...PARAMS, 'throw new Error("probe");\n//# sourceURL=' + SOURCE_URL);
      await probe();
    } catch (e) {
      const m = FRAME_RE.exec(typeof e.stack === 'string' ? e.stack : '');
      if (m && Number(m[1]) >= 1) lineOffset = Number(m[1]) - 1;
    }
  }

  self.onmessage = async (ev) => {
    const code = ev.data.code;
    const mod = { exports: {} };
    await calibrate();
    let fn;
    try {
      fn = new AsyncFunction(...PARAMS, code + '\n//# sourceURL=' + SOURCE_URL);
    } catch (e) {
      uncaught(e, { syntax: e instanceof SyntaxError });
      return;
    }
    startedAt = performance.now();
    try {
      await fn(requireShim, mod, mod.exports, '/script.js', '/');
      // wait for timers started by the code, and for promise callbacks to settle
      await sleep(0);
      while (pendingTimers.size > 0 && !finished) await sleep(4);
      await sleep(0);
    } catch (e) {
      uncaught(e);
    }
    finish();
  };
}
