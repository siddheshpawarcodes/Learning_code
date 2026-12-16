// Client-side search over the course navigation model (no server, no network).
// The index is built once from the model: topic titles and scope text, phase titles,
// guides, cheatsheets and assessments.
import { GUIDES, CHEATSHEETS } from './curriculum.js?v=20261221';
import { routeFor } from './markdown.js?v=20261221';
import { iconSvg } from './icons.js?v=20261221';

const MAX_RESULTS = 8;

const norm = (s) => String(s || '').toLowerCase().replace(/[^a-z0-9+#.\s]/g, ' ').replace(/\s+/g, ' ').trim();

export function buildIndex(model) {
  const out = [];
  const add = (path, title, label, kind, extra, bias) => {
    out.push({ path, title, label, kind, t: norm(title), x: norm(extra), bias: bias || 0 });
  };
  for (const g of GUIDES) add(g.path, g.title, 'Guide', 'guide', '', 0);
  for (const phase of model.phases) {
    const pl = 'Phase ' + phase.id + ' · ' + phase.title;
    add(phase.readme, 'Phase ' + phase.id + ': ' + phase.title, 'Phase overview', 'phase', phase.why, -1);
    for (const item of phase.items) {
      if (item.kind === 'topic') {
        add(item.lesson, item.title, pl, 'lesson', item.scope, 2);
        add(item.examples, item.title + ': examples', pl + ' · Examples', 'examples', '', -3);
        add(item.problems, item.title + ': practice problems', pl + ' · Practice', 'problems', '', -3);
      } else {
        add(item.path, item.title, 'Phase ' + phase.id + ' · ' + phase.title, item.kind, '', 1);
      }
    }
  }
  // Track lessons: the language name is an extra keyword so a search for it lists them.
  for (const track of model.tracks || []) {
    const js = track.lang === 'js';
    const name = js ? 'JavaScript' : 'Python';
    add(track.readme, name + ': ' + track.title, name + ' · Track overview', 'phase', (js ? 'javascript js ' : 'python ') + track.why, -1);
    for (const item of track.items) add(item.path, item.title, name + ' · ' + track.title, 'lesson', (js ? 'javascript js ' : 'python py ') + item.why, 1);
  }
  for (const c of CHEATSHEETS) add(c.path, c.title, 'Cheatsheet', 'cheatsheet', '', 1);
  for (const a of model.assessments) add(a.path, a.title, 'Assessment', 'assessment', '', 0);
  return out;
}

function wordStart(hay, tok) {
  return hay === tok || hay.startsWith(tok + ' ') || hay.includes(' ' + tok);
}

export function search(index, query) {
  const toks = norm(query).split(' ').filter(Boolean);
  if (!toks.length) return [];
  const scored = [];
  for (const e of index) {
    let score = e.bias;
    let ok = true;
    for (const tok of toks) {
      if (wordStart(e.t, tok)) score += e.t.startsWith(tok) ? 12 : 9;
      else if (e.t.includes(tok)) score += 5;
      else if (wordStart(e.x, tok)) score += 3;
      else if (e.x.includes(tok)) score += 1;
      else {
        ok = false;
        break;
      }
    }
    if (ok) scored.push({ e, score });
  }
  scored.sort((a, b) => b.score - a.score || a.e.title.length - b.e.title.length);
  return scored.slice(0, MAX_RESULTS).map((s) => s.e);
}

const KIND_ICON = { lesson: 'book', examples: 'code', problems: 'check', guide: 'flag', cheatsheet: 'sheet', assessment: 'trophy', phase: 'layers', code: 'code' };

export function setupSearch(model) {
  const input = document.getElementById('search-input');
  const list = document.getElementById('search-results');
  const status = document.getElementById('search-status');
  if (!input || !list) return;
  const index = buildIndex(model);
  let results = [];
  let active = -1;
  input.disabled = false;

  const close = () => {
    list.hidden = true;
    input.setAttribute('aria-expanded', 'false');
    input.removeAttribute('aria-activedescendant');
    active = -1;
  };
  const setActive = (i) => {
    const opts = list.querySelectorAll('[role="option"]');
    opts.forEach((o, k) => o.setAttribute('aria-selected', String(k === i)));
    active = i;
    if (i >= 0 && opts[i]) {
      input.setAttribute('aria-activedescendant', opts[i].id);
      opts[i].scrollIntoView({ block: 'nearest' });
    } else input.removeAttribute('aria-activedescendant');
  };
  const go = (entry) => {
    close();
    input.value = '';
    input.blur();
    location.hash = routeFor(entry.path);
  };
  const show = () => {
    const q = input.value.trim();
    list.textContent = '';
    if (!q) {
      close();
      status.textContent = '';
      return;
    }
    results = search(index, q);
    if (!results.length) {
      const li = document.createElement('li');
      li.className = 'sr-empty';
      li.setAttribute('role', 'presentation');
      li.innerHTML = iconSvg('search', 18) + '<span></span>';
      li.lastChild.textContent = 'No matches for “' + q + '”. Try a shorter word.';
      list.append(li);
    }
    results.forEach((r, i) => {
      const li = document.createElement('li');
      li.id = 'sr-' + i;
      li.setAttribute('role', 'option');
      li.setAttribute('aria-selected', 'false');
      li.className = 'sr-item';
      li.innerHTML = '<span class="sr-ico">' + iconSvg(KIND_ICON[r.kind] || 'file', 16) + '</span><span class="sr-text"><span class="sr-title"></span><span class="sr-label"></span></span>';
      li.querySelector('.sr-title').textContent = r.title;
      li.querySelector('.sr-label').textContent = r.label;
      li.addEventListener('mousedown', (e) => e.preventDefault());
      li.addEventListener('click', () => go(r));
      li.addEventListener('mousemove', () => {
        if (active !== i) setActive(i);
      });
      list.append(li);
    });
    list.hidden = false;
    input.setAttribute('aria-expanded', 'true');
    active = -1;
    input.removeAttribute('aria-activedescendant');
    status.textContent = results.length ? results.length + ' result' + (results.length === 1 ? '' : 's') + ' available. Use the arrow keys, then Enter.' : 'No results.';
  };

  input.addEventListener('input', show);
  input.addEventListener('focus', () => {
    if (input.value.trim()) show();
  });
  input.addEventListener('blur', () => setTimeout(close, 100));
  input.addEventListener('keydown', (e) => {
    if (e.key === 'ArrowDown' || e.key === 'ArrowUp') {
      if (list.hidden) show();
      if (!results.length) return;
      e.preventDefault();
      const n = results.length;
      setActive(e.key === 'ArrowDown' ? (active + 1) % n : (active - 1 + n) % n);
    } else if (e.key === 'Enter') {
      const pick = results[active >= 0 ? active : 0];
      if (!list.hidden && pick) {
        e.preventDefault();
        go(pick);
      }
    } else if (e.key === 'Escape') {
      if (!list.hidden || input.value) {
        e.preventDefault();
        e.stopPropagation();
        input.value = '';
        close();
      } else input.blur();
    }
  });
  document.addEventListener('keydown', (e) => {
    if (e.key !== '/' || e.ctrlKey || e.metaKey || e.altKey) return;
    const t = e.target;
    if (t && (t.tagName === 'INPUT' || t.tagName === 'TEXTAREA' || t.tagName === 'SELECT' || t.isContentEditable)) return;
    e.preventDefault();
    document.body.classList.remove('nav-open');
    input.focus();
    input.select();
  });
}
