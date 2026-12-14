// Markdown -> DOM: rendering, link rewriting, heading ids, task-list checkboxes, code blocks.
import * as store from './store.js?v=20261214';
import { decorateCode } from './runner.js?v=20261214';

export function slugify(text) {
  return text
    .trim()
    .toLowerCase()
    .replace(/[^\p{L}\p{N}\s_-]/gu, '')
    .replace(/\s/g, '-');
}

export function dirname(path) {
  const i = path.lastIndexOf('/');
  return i < 0 ? '' : path.slice(0, i + 1);
}

// Resolve a relative href against the markdown file it appears in. Returns { path, hash } or null.
export function resolveRelative(basePath, href) {
  try {
    const u = new URL(href, 'http://local.invalid/' + basePath);
    if (u.host !== 'local.invalid') return null;
    let p = decodeURIComponent(u.pathname.replace(/^\//, ''));
    return { path: p, hash: u.hash ? u.hash.slice(1) : '' };
  } catch (e) {
    return null;
  }
}

export function routeFor(path, hash) {
  return '#/' + encodeURI(path) + (hash ? '#' + hash : '');
}

function toHtml(md) {
  if (window.marked && window.marked.parse) {
    // Lesson headers are consecutive "> **Label:** value" lines: keep each on its own line.
    const withBreaks = md.replace(/^(> \*\*[^\n]*?)[ ]*\n(?=> \*\*)/gm, '$1  \n');
    return window.marked.parse(withBreaks, { gfm: true });
  }
  const esc = md.replace(/&/g, '&amp;').replace(/</g, '&lt;');
  return '<p class="notice">The Markdown library could not be loaded (are you offline?). Showing the raw text.</p><pre><code>' + esc + '</code></pre>';
}

function rewriteLinks(root, basePath) {
  for (const a of root.querySelectorAll('a[href]')) {
    const href = a.getAttribute('href');
    if (/^(https?:|mailto:|tel:)/i.test(href)) {
      a.target = '_blank';
      a.rel = 'noopener noreferrer';
    } else if (/^javascript:/i.test(href)) {
      a.removeAttribute('href');
    } else if (href.startsWith('#')) {
      a.dataset.anchor = href.slice(1);
      a.setAttribute('href', routeFor(basePath, href.slice(1)));
    } else {
      const r = resolveRelative(basePath, href);
      if (!r) continue;
      let path = r.path;
      if (path === '' || path.endsWith('/')) path += 'README.md';
      if (/\.(md|js|py)$/.test(path)) {
        a.setAttribute('href', routeFor(path, r.hash));
      } else {
        // any other file: link to the raw file on this same site
        a.setAttribute('href', encodeURI(path));
        a.target = '_blank';
        a.rel = 'noopener';
      }
    }
  }
  for (const img of root.querySelectorAll('img[src]')) {
    const src = img.getAttribute('src');
    if (/^(https?:|data:)/i.test(src)) continue;
    const r = resolveRelative(basePath, src);
    if (r) img.setAttribute('src', encodeURI(r.path));
    img.loading = 'lazy';
  }
}

function addHeadingIds(root, used) {
  for (const h of root.querySelectorAll('h1, h2, h3, h4, h5, h6')) {
    if (h.id) continue;
    let id = slugify(h.textContent);
    if (!id) continue;
    let n = used.get(id) || 0;
    used.set(id, n + 1);
    if (n) id += '-' + n;
    h.id = id;
  }
}

function wrapTables(root) {
  for (const t of root.querySelectorAll('table')) {
    if (t.parentElement.classList.contains('table-wrap')) continue;
    const w = document.createElement('div');
    w.className = 'table-wrap';
    t.replaceWith(w);
    w.appendChild(t);
  }
}

// Counts task-list items outside fenced code, so checkbox indexes are stable per file.
export function countTasks(md) {
  let n = 0;
  let fence = null;
  for (const line of md.split('\n')) {
    const f = /^\s*(`{3,}|~{3,})/.exec(line);
    if (f) {
      if (!fence) fence = f[1];
      else if (f[1][0] === fence[0] && f[1].length >= fence.length) fence = null;
      continue;
    }
    if (!fence && /^\s*(?:[-*+]|\d+[.)])\s+\[[ xX]\]\s/.test(line)) n++;
  }
  return n;
}

function activateCheckboxes(root, path, base) {
  const boxes = root.querySelectorAll('input[type="checkbox"]');
  boxes.forEach((box, i) => {
    const index = base + i;
    box.disabled = false;
    box.removeAttribute('disabled');
    box.dataset.index = index;
    box.checked = store.isChecked(path, index);
    const li = box.closest('li');
    if (li) li.classList.add('task');
    const label = li ? li.textContent.trim().slice(0, 80) : 'Task';
    box.setAttribute('aria-label', label);
    box.addEventListener('change', () => store.setChecked(path, index, box.checked));
  });
}

function stripUnsafe(root) {
  root.querySelectorAll('script').forEach((s) => s.remove());
  root.querySelectorAll('*').forEach((el) => {
    for (const attr of Array.from(el.attributes)) {
      if (/^on/i.test(attr.name)) el.removeAttribute(attr.name);
    }
  });
}

// Render a markdown string into `el` (replacing its content).
// opts: { path, base (first checkbox index), used (heading id counter), starters (key prefix for editors) }
export function renderInto(el, md, opts) {
  el.innerHTML = toHtml(md);
  stripUnsafe(el);
  rewriteLinks(el, opts.path);
  addHeadingIds(el, opts.used || new Map());
  wrapTables(el);
  activateCheckboxes(el, opts.path, opts.base || 0);
  decorateCode(el, { path: opts.path, key: opts.key || '' });
}

// ---------------------------------------------------------------------------
// Problems files: split into preamble / problems / solutions and render lazily.
// ---------------------------------------------------------------------------
function splitBlocks(md) {
  const blocks = [];
  let cur = { type: 'md', lines: [] };
  let fence = null;
  const push = () => {
    if (cur.lines.length) blocks.push(cur);
  };
  for (const line of md.split('\n')) {
    const f = /^\s*(`{3,}|~{3,})/.exec(line);
    if (f) {
      if (!fence) fence = f[1];
      else if (f[1][0] === fence[0] && f[1].length >= fence.length) fence = null;
    }
    if (!fence && !f) {
      const m = /^###\s+(Problem|Solution)\s+(\d+)\b[:.]?\s*(.*)$/i.exec(line);
      if (m) {
        push();
        cur = { type: m[1].toLowerCase(), n: m[2], title: m[3].trim(), lines: [] };
        continue;
      }
      if (/^##\s/.test(line)) {
        push();
        cur = { type: 'md', lines: [line] };
        continue;
      }
    }
    cur.lines.push(line);
  }
  push();
  for (const b of blocks) b.text = b.lines.join('\n');
  return blocks;
}

// Record where each problem's checkboxes sit, so progress can be counted per problem.
export function learnProblems(path, md) {
  const groups = [];
  let base = 0;
  for (const b of splitBlocks(md)) {
    const n = countTasks(b.text);
    if (b.type === 'problem' && n) groups.push([base, n]);
    base += n;
  }
  store.setProblems(path, groups);
}

export function isProblemSet(md) {
  return (md.match(/^###\s+Problem\s+\d+/gim) || []).length >= 2;
}

export function renderProblems(container, md, path) {
  const blocks = splitBlocks(md);
  const used = new Map();
  let base = 0;
  for (const b of blocks) {
    b.base = base;
    base += countTasks(b.text);
  }
  store.setTotal(path, base);
  learnProblems(path, md);

  let solWrap = null;
  let solList = null;
  const solDetails = new Map();

  const lazyDetails = (b, cls) => {
    const d = document.createElement('details');
    d.className = cls;
    const diff = /\*\*Difficulty:\*\*\s*([A-Za-z]+)/.exec(b.text);
    const s = document.createElement('summary');
    const label = (b.type === 'problem' ? 'Problem ' : 'Solution ') + b.n + (b.title ? ': ' + b.title : '');
    const t = document.createElement('span');
    t.className = 'sum-title';
    t.textContent = label;
    s.appendChild(t);
    if (b.type === 'problem' && diff) {
      const badge = document.createElement('span');
      badge.className = 'badge diff-' + diff[1].toLowerCase();
      badge.textContent = diff[1];
      s.appendChild(badge);
    }
    d.appendChild(s);
    const body = document.createElement('div');
    body.className = 'lazy-body md';
    d.appendChild(body);
    let done = false;
    d.addEventListener('toggle', () => {
      if (!d.open || done) return;
      done = true;
      renderInto(body, b.text, { path, base: b.base, used, key: b.type + b.n });
      if (b.type === 'problem' && solDetails.size) {
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'btn small';
        btn.textContent = 'Go to solution ' + b.n;
        btn.addEventListener('click', () => openSolution(b.n));
        body.appendChild(btn);
      }
    });
    return d;
  };

  const openSolution = (n) => {
    if (solWrap) {
      solWrap.querySelector('.sol-toggle').setAttribute('aria-expanded', 'true');
      solList.hidden = false;
    }
    const d = solDetails.get(n);
    if (d) {
      d.open = true;
      d.scrollIntoView({ block: 'start' });
    }
  };

  // Solutions must be registered before problem bodies render, so collect first.
  const frag = document.createDocumentFragment();
  const solutions = blocks.filter((b) => b.type === 'solution');
  for (const b of blocks) {
    if (b.type === 'md') {
      solWrap = null;
      const sec = document.createElement('section');
      sec.className = 'md';
      renderInto(sec, b.text, { path, base: b.base, used, key: 'md' + b.base });
      frag.appendChild(sec);
      if (/^##\s+Solutions/i.test(b.text) && solutions.length) {
        solWrap = document.createElement('div');
        solWrap.className = 'solutions';
        const btn = document.createElement('button');
        btn.type = 'button';
        btn.className = 'btn sol-toggle';
        btn.setAttribute('aria-expanded', 'false');
        btn.textContent = 'Show solutions (' + solutions.length + ')';
        solList = document.createElement('div');
        solList.hidden = true;
        btn.addEventListener('click', () => {
          const open = solList.hidden;
          solList.hidden = !open;
          btn.setAttribute('aria-expanded', String(open));
          btn.textContent = (open ? 'Hide solutions (' : 'Show solutions (') + solutions.length + ')';
        });
        solWrap.appendChild(btn);
        solWrap.appendChild(solList);
        frag.appendChild(solWrap);
      }
    } else if (b.type === 'problem') {
      frag.appendChild(lazyDetails(b, 'lazy problem'));
    } else if (b.type === 'solution') {
      const d = lazyDetails(b, 'lazy solution');
      solDetails.set(b.n, d);
      (solList || frag).appendChild(d);
    }
  }
  container.innerHTML = '';
  container.appendChild(frag);
}

export function renderDocument(container, md, path) {
  store.setTotal(path, countTasks(md));
  renderInto(container, md, { path, base: 0, key: 'doc' });
}
