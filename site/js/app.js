// App shell: sidebar, hash router, home dashboard, topic pages, progress UI, menu.
import { SITE_NAME, SITE_TAGLINE, REPO_URL } from './config.js?v=20261214';
import * as store from './store.js?v=20261214';
import { loadModel, unitForPath, prevNext, unitPath, GUIDES, CHEATSHEETS } from './curriculum.js?v=20261214';
import { renderDocument, renderProblems, isProblemSet, learnProblems, routeFor } from './markdown.js?v=20261214';
import { decorateCode } from './runner.js?v=20261214';
import { icon } from './icons.js?v=20261214';
import { setupSearch } from './search.js?v=20261214';

const $ = (sel, root = document) => root.querySelector(sel);

function h(tag, attrs, ...kids) {
  const n = document.createElement(tag);
  for (const [k, v] of Object.entries(attrs || {})) {
    if (v == null || v === false) continue;
    if (k === 'class') n.className = v;
    else if (k === 'text') n.textContent = v;
    else if (k.startsWith('on')) n.addEventListener(k.slice(2), v);
    else n.setAttribute(k, v === true ? '' : v);
  }
  for (const kid of kids.flat()) {
    if (kid == null || kid === false) continue;
    n.append(kid.nodeType ? kid : document.createTextNode(kid));
  }
  return n;
}

let model = null;
let navToken = 0;
let currentPath = null;
const sidebar = { links: new Map(), unitLinks: new Map(), phaseCounts: new Map(), phaseBars: new Map(), phaseEls: new Map(), trackCounts: new Map(), trackBars: new Map() };
let pageRefresh = null; // called when progress changes, to update the open page header

// ---------- availability learned from real fetches (never probed, to keep the console quiet) ----------
const AVAIL_KEY = 'jsdsa.missing';
let missing = {};
try {
  missing = JSON.parse(sessionStorage.getItem(AVAIL_KEY) || '{}');
} catch (e) {
  missing = {};
}
function noteAvailability(path, ok) {
  if (ok) delete missing[path];
  else missing[path] = 1;
  try {
    sessionStorage.setItem(AVAIL_KEY, JSON.stringify(missing));
  } catch (e) {
    /* ignore */
  }
  const unit = unitForPath(model, path);
  if (unit && path === unitPath(unit)) {
    const a = sidebar.unitLinks.get(unit.id);
    if (a) a.classList.toggle('soon', !ok);
  }
}

// ---------- theme ----------
function applyTheme(t) {
  document.documentElement.dataset.theme = t;
  const btn = $('#theme-btn');
  if (btn) {
    btn.setAttribute('aria-label', t === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
    btn.setAttribute('aria-pressed', String(t === 'light'));
    btn.dataset.mode = t;
  }
  const meta = $('meta[name="theme-color"]');
  if (meta) meta.content = t === 'dark' ? '#14100f' : '#f6f3f0';
}

// ---------- progress ----------
const unitDone = (u) => store.isDone(u.id);

function overall() {
  const total = model.units.length;
  const done = model.units.filter(unitDone).length;
  return { done, total };
}

function refreshProgressUI() {
  const { done, total } = overall();
  $('#overall-text').textContent = done + '/' + total;
  $('#overall-bar').style.width = (total ? (done / total) * 100 : 0) + '%';
  $('#overall').setAttribute('aria-label', 'Overall progress: ' + done + ' of ' + total + ' topics done');
  for (const phase of model.phases) {
    const d = phase.units.filter(unitDone).length;
    const c = sidebar.phaseCounts.get(phase.id);
    if (c) c.textContent = d + '/' + phase.units.length;
    const pb = sidebar.phaseBars.get(phase.id);
    if (pb) pb.style.width = (phase.units.length ? (d / phase.units.length) * 100 : 0) + '%';
  }
  for (const track of model.tracks) {
    const d = track.units.filter(unitDone).length;
    const c = sidebar.trackCounts.get(track.id);
    if (c) c.textContent = d + '/' + track.units.length;
    const pb = sidebar.trackBars.get(track.id);
    if (pb) pb.style.width = (track.units.length ? (d / track.units.length) * 100 : 0) + '%';
  }
  for (const [id, a] of sidebar.unitLinks) {
    const unit = model.units.find((u) => u.id === id) || model.pyUnits.find((u) => u.id === id);
    if (!unit) continue;
    const state = a.querySelector('.state');
    const isDone = unitDone(unit);
    a.classList.toggle('done', isDone);
    let ticks = 0;
    if (unit.kind === 'topic') ticks = store.countChecked(unit.lesson) + store.countChecked(unit.problems);
    state.textContent = isDone ? '✓' : ticks ? String(ticks) : '';
    state.title = isDone ? 'Done' : ticks ? ticks + ' checklist items ticked' : '';
  }
  if (pageRefresh) pageRefresh();
}

// ---------- sidebar ----------
const GUIDE_ICONS = { 'START-HERE.md': 'play', 'STUDY-PLAN.md': 'calendar', 'LEARNING-ROADMAP.md': 'map', 'README.md': 'book' };

function navLink(path, text, extra) {
  const a = h('a', { href: routeFor(path), class: 'nav-link' }, text);
  a.dataset.path = path;
  if (extra) extra(a);
  sidebar.links.set(path, a);
  return a;
}

function iconLink(path, text, iconName) {
  return navLink(path, '', (a) => a.setAttribute('title', text) || a.append(h('span', { class: 'nico' }, icon(iconName, 18)), h('span', { class: 'ntext' }, text)));
}

function buildSidebar() {
  const nav = $('#nav');
  nav.innerHTML = '';
  const home = h('a', { href: '#/', class: 'nav-link', 'data-home': '', title: 'Home' }, h('span', { class: 'nico' }, icon('home', 18)), h('span', { class: 'ntext' }, 'Home'));
  sidebar.home = home;
  nav.append(h('div', { class: 'nav-group' }, home, GUIDES.map((g) => iconLink(g.path, g.title, GUIDE_ICONS[g.path] || 'file'))));

  nav.append(h('p', { class: 'nav-heading' }, 'Course'));
  for (const phase of model.phases) {
    const count = h('span', { class: 'pcount' }, '');
    const pbar = h('span', { class: 'pbar-fill' });
    sidebar.phaseCounts.set(phase.id, count);
    sidebar.phaseBars.set(phase.id, pbar);
    const d = h(
      'details',
      { class: 'nav-phase' },
      h(
        'summary',
        { title: 'Phase ' + phase.id + ': ' + phase.title },
        h('span', { class: 'pnum' }, String(phase.id)),
        h('span', { class: 'ptext' }, h('span', { class: 'ptitle' }, phase.title), h('span', { class: 'pbar' }, pbar)),
        count
      )
    );
    d.dataset.phase = phase.id;
    sidebar.phaseEls.set(phase.id, d);
    const list = h('div', { class: 'nav-list' });
    list.append(navLink(phase.readme, 'Phase overview'));
    for (const item of phase.items) {
      if (item.kind === 'topic') {
        const a = navLink(item.lesson, '', (el) => {
          el.className = 'nav-link nav-topic';
          el.append(h('span', { class: 'num' }, item.label), h('span', { class: 't' }, item.title), h('span', { class: 'state' }));
          if (missing[item.lesson]) el.classList.add('soon');
        });
        sidebar.unitLinks.set(item.id, a);
        list.append(a);
      } else {
        const a = navLink(item.path, '', (el) => {
          el.className = 'nav-link nav-topic';
          el.append(h('span', { class: 'num' }, item.label), h('span', { class: 't' }, item.title), h('span', { class: 'state' }));
        });
        if (item.kind === 'guide') sidebar.unitLinks.set(item.id, a);
        list.append(a);
      }
    }
    d.append(list);
    nav.append(d);
  }

  if (model.tracks.length) {
    nav.append(h('p', { class: 'nav-heading' }, 'Python'));
    for (const track of model.tracks) {
      const count = h('span', { class: 'pcount' }, '');
      const pbar = h('span', { class: 'pbar-fill' });
      sidebar.trackCounts.set(track.id, count);
      sidebar.trackBars.set(track.id, pbar);
      const d = h(
        'details',
        { class: 'nav-phase' },
        h(
          'summary',
          { title: 'Python: ' + track.title },
          h('span', { class: 'pnum' }, 'py'),
          h('span', { class: 'ptext' }, h('span', { class: 'ptitle' }, track.title), h('span', { class: 'pbar' }, pbar)),
          count
        )
      );
      d.dataset.track = track.id;
      const list = h('div', { class: 'nav-list' });
      list.append(navLink(track.readme, 'Track overview'));
      for (const item of track.items) {
        const a = navLink(item.path, '', (el) => {
          el.className = 'nav-link nav-topic';
          el.append(h('span', { class: 'num' }, item.label), h('span', { class: 't' }, item.title), h('span', { class: 'state' }));
        });
        sidebar.unitLinks.set(item.id, a);
        list.append(a);
      }
      d.append(list);
      nav.append(d);
    }
  }

  const more = (title, items, iconName) => {
    const d = h('details', { class: 'nav-phase' }, h('summary', { title }, h('span', { class: 'pnum ico-only' }, icon(iconName, 16)), h('span', { class: 'ptext' }, h('span', { class: 'ptitle' }, title))));
    d.append(h('div', { class: 'nav-list' }, items.map((g) => navLink(g.path, g.title))));
    return d;
  };
  nav.append(h('p', { class: 'nav-heading' }, 'Reference'), more('Assessments', model.assessments, 'trophy'), more('Cheatsheets', CHEATSHEETS, 'sheet'));
  sidebar.moreEls = Array.from(nav.querySelectorAll('details')).slice(-2);
  // In the icon-only sidebar a phase icon expands the sidebar instead of opening a hidden list.
  nav.addEventListener('click', (e) => {
    const sum = e.target.closest('summary');
    if (sum && collapsed()) setCollapsed(false);
  });
}

function highlightNav(path) {
  for (const a of $('#nav').querySelectorAll('[aria-current]')) a.removeAttribute('aria-current');
  let target = null;
  if (path == null) target = sidebar.home;
  else {
    const unit = unitForPath(model, path);
    if (unit) target = sidebar.unitLinks.get(unit.id);
    if (!target) target = sidebar.links.get(path);
  }
  if (!target) return;
  target.setAttribute('aria-current', 'page');
  const d = target.closest('details');
  if (d) d.open = true;
  const nav = $('#nav');
  // keep the active link visible without moving the page
  const top = target.offsetTop;
  if (top < nav.scrollTop || top > nav.scrollTop + nav.clientHeight - 80) nav.scrollTop = Math.max(0, top - 120);
}

// ---------- small UI pieces ----------
function html(str) {
  const t = document.createElement('template');
  t.innerHTML = str.trim();
  return t.content.firstChild;
}

// A card with a small icon, a title, a line of text and optional actions (empty, loading and error states).
function stateCard(kind, title, text, ...actions) {
  const iconName = { loading: 'loader', error: 'alert', soon: 'sprout', empty: 'inbox' }[kind] || 'inbox';
  const box = h('section', { class: 'state-card state-' + kind, role: kind === 'error' ? 'alert' : kind === 'loading' ? 'status' : null });
  box.append(h('span', { class: 'state-ico' + (kind === 'loading' ? ' spin' : ''), 'aria-hidden': 'true' }, icon(iconName, 28)), h('h1', {}, title));
  if (text) box.append(h('p', {}, text));
  const acts = actions.flat().filter(Boolean);
  if (acts.length) box.append(h('p', { class: 'state-actions' }, acts));
  return box;
}

function doneToggle(unit) {
  const input = h('input', { type: 'checkbox', id: 'done-toggle' });
  input.checked = unitDone(unit);
  input.addEventListener('change', () => store.setDone(unit.id, input.checked));
  return h('label', { class: 'done-toggle', for: 'done-toggle' }, input, h('span', {}, 'Mark ' + (unit.kind === 'topic' ? 'topic' : 'lesson') + ' done'));
}

const pctOf = (n, total) => (total ? Math.min(100, Math.round((n / total) * 100)) : 0);

// One labelled progress row: "Practice 12/50" with a thin bar. update() reads the store.
function miniStat(label, path, fallbackTotal) {
  const fill = h('i');
  const val = h('span', { class: 'mini-v' });
  const el = h('div', { class: 'mini' }, h('span', { class: 'mini-l' }, label), h('span', { class: 'mini-bar', role: 'presentation' }, fill), val);
  el.update = () => {
    const c = store.countChecked(path);
    const t = store.getTotal(path) || fallbackTotal || 0;
    val.textContent = t ? c + '/' + t : c + ' ticked';
    fill.style.width = pctOf(c, t) + '%';
    el.title = label + ': ' + val.textContent;
  };
  return el;
}

// Practice row: counts problems (not ticks) that have an Attempted or Solved tick, out of 50.
function problemStat(path) {
  const per = model.manifest.problemsPerTopic || 50;
  const fill = h('i');
  const val = h('span', { class: 'mini-v' });
  const el = h('div', { class: 'mini' }, h('span', { class: 'mini-l' }, 'Practice problems'), h('span', { class: 'mini-bar', role: 'presentation' }, fill), val);
  el.update = () => {
    const c = store.countProblems(path);
    const t = store.problemTotal(path) || per;
    val.textContent = c + '/' + t;
    fill.style.width = pctOf(c, t) + '%';
    el.title = 'Practice problems attempted or solved: ' + val.textContent;
  };
  // Existing saved progress: learn where the problems sit in the file the first time, without opening it.
  if (!store.problemTotal(path)) {
    fetchText(path).then((r) => {
      if (r.status === 'ok' && isProblemSet(r.text)) {
        learnProblems(path, r.text);
        el.update();
      }
    });
  }
  return el;
}

function topicTabs(topic, path) {
  const per = model.manifest.problemsPerTopic || 50;
  const tabs = [
    [topic.lesson, 'Lesson'],
    [topic.examples, 'Examples'],
    [topic.problems, 'Practice (' + per + ')'],
  ];
  return h(
    'nav',
    { class: 'tabs', 'aria-label': 'Topic sections' },
    tabs.map(([p, label]) => h('a', { href: routeFor(p), 'aria-current': p === path ? 'page' : null }, label))
  );
}

function pageHeader(path, meta) {
  const frag = document.createDocumentFragment();
  const unit = unitForPath(model, path);
  const phase = meta && (meta.phase || (meta.topic && meta.topic.phase));
  if (phase) {
    const crumb = h('p', { class: 'crumb' }, h('a', { href: routeFor(phase.readme) }, 'Phase ' + phase.id + ': ' + phase.title));
    if (meta.topic) crumb.append(' · Level ' + meta.topic.level + ' · about ' + meta.topic.hours + ' hours');
    frag.append(crumb);
  }
  const track = meta && meta.track;
  if (track) frag.append(h('p', { class: 'crumb' }, h('a', { href: routeFor(track.readme) }, 'Python: ' + track.title)));
  pageRefresh = null;
  if (meta && meta.topic) {
    const t = meta.topic;
    // The totals are learned when a page is first opened; until then only the ticked count is shown.
    const lesson = miniStat('Lesson checklist', t.lesson, 0);
    const practice = problemStat(t.problems);
    const row = h('div', { class: 'topic-row card' }, doneToggle(t), h('div', { class: 'minis' }, lesson, practice));
    frag.append(topicTabs(t, path), row);
    pageRefresh = () => {
      lesson.update();
      practice.update();
      const box = $('#done-toggle');
      if (box) box.checked = unitDone(t);
    };
    pageRefresh();
  } else if (unit) {
    const row = h('div', { class: 'topic-row card' }, doneToggle(unit));
    frag.append(row);
    pageRefresh = () => {
      const box = $('#done-toggle');
      if (box) box.checked = unitDone(unit);
    };
  }
  return frag;
}

function pageNav(path) {
  const unit = unitForPath(model, path);
  if (!unit) return null;
  const { prev, next } = prevNext(model, unit);
  const side = (u, dir) =>
    u
      ? h(
          'a',
          { class: 'pn pn-' + dir, href: routeFor(unitPath(u)) },
          h('span', { class: 'pn-dir' }, dir === 'prev' ? 'Previous' : 'Next'),
          h('span', { class: 'pn-title' }, u.title)
        )
      : h('span', { class: 'pn pn-empty' });
  return h('nav', { class: 'prevnext', 'aria-label': 'Previous and next topic' }, side(prev, 'prev'), side(next, 'next'));
}

async function fetchText(path) {
  try {
    const res = await fetch(encodeURI(path));
    if (res.status === 404) return { status: 'missing' };
    if (!res.ok) return { status: 'error', message: 'The server answered ' + res.status + '.' };
    const text = await res.text();
    if (!text.trim() || /^\s*<!doctype html/i.test(text)) return { status: 'missing' };
    return { status: 'ok', text };
  } catch (e) {
    const why = location.protocol === 'file:'
      ? 'Browsers block loading lessons from a file on disk. Start a local server in the course folder (python3 -m http.server 8000) and open http://localhost:8000/ instead.'
      : 'The page could not be reached. Check your internet connection (or that your local server is still running), then press Try again.';
    return { status: 'error', message: why };
  }
}

function soonView(path, meta, kindLabel) {
  const box = stateCard(
    'soon',
    'Coming soon',
    'The ' + kindLabel + ' for ' + (meta && meta.topic ? '“' + meta.topic.title + '”' : 'this page') + ' has not been written yet. It will appear here as soon as it is published.',
    h('a', { class: 'btn primary', href: '#/' }, 'Back to the home page')
  );
  if (meta && meta.topic) {
    const t = meta.topic;
    const more = h('div', { class: 'state-more' }, h('h2', {}, 'What this topic will cover'), h('p', {}, t.scope));
    if (t.prerequisites && t.prerequisites.length) more.append(h('p', { class: 'muted' }, 'Prerequisites: ' + t.prerequisites.join(', ')));
    box.insertBefore(more, box.querySelector('.state-actions'));
  }
  return box;
}

function errorView(path, message) {
  const box = stateCard('error', 'Could not load this page', message, h('button', { class: 'btn primary', type: 'button', onclick: () => render(true) }, 'Try again'));
  box.insertBefore(h('p', { class: 'muted state-path' }, path), box.querySelector('.state-actions'));
  return box;
}

// ---------- pages ----------
const unitTime = (u) => (u.kind === 'topic' ? 'about ' + u.hours + ' h' : 'Read');
const unitLabel = (u) => (u.kind === 'topic' ? 'Phase ' + u.phase.id + ' · Topic ' + u.label : 'Phase ' + u.phase.id + ' · Guide');

function donut(done, inProg, total) {
  const R = 54;
  const C = 2 * Math.PI * R;
  const seg = (n, offset, cls) => {
    const len = total ? (n / total) * C : 0;
    return len ? '<circle class="' + cls + '" cx="70" cy="70" r="' + R + '" stroke-dasharray="' + len.toFixed(2) + ' ' + (C - len).toFixed(2) + '" stroke-dashoffset="' + (-offset).toFixed(2) + '"/>' : '';
  };
  const pct = pctOf(done, total);
  return html(
    '<svg class="donut" viewBox="0 0 140 140" role="img" aria-label="' + pct + ' percent complete: ' + done + ' of ' + total + ' topics done">' +
      '<defs><linearGradient id="dg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#e8470f"/><stop offset="1" stop-color="#f6a04b"/></linearGradient></defs>' +
      '<g transform="rotate(-90 70 70)" fill="none" stroke-width="16" stroke-linecap="butt">' +
      '<circle class="d-track" cx="70" cy="70" r="' + R + '"/>' +
      seg(inProg, (done / (total || 1)) * C, 'd-prog') +
      seg(done, 0, 'd-done') +
      '</g><text x="70" y="68" class="d-pct" text-anchor="middle">' + pct + '%</text><text x="70" y="88" class="d-sub" text-anchor="middle">complete</text></svg>'
  );
}

function renderHome() {
  const main = $('#content');
  main.innerHTML = '';
  pageRefresh = null;
  document.title = SITE_NAME;
  const units = model.units;
  const total = units.length;
  const done = units.filter(unitDone).length;
  const inProg = units.filter((u) => !unitDone(u) && u.kind === 'topic' && store.countChecked(u.lesson) + store.countChecked(u.problems) > 0).length;
  const remaining = total - done;
  const pending = units.filter((u) => !unitDone(u));
  const nextUnit = pending[0];
  const pct = pctOf(done, total);

  const wrap = h('div', { class: 'home' });

  // Hero banner
  const headline = !total ? SITE_NAME : !done ? 'Start learning JavaScript and DSA' : !nextUnit ? 'You have finished the course' : 'Keep going, ' + pct + '% done';
  const line = nextUnit ? 'Next: ' + nextUnit.title + ' (' + unitTime(nextUnit) + ').' : SITE_TAGLINE;
  const heroBtn = nextUnit
    ? h('a', { class: 'btn light', href: routeFor(unitPath(nextUnit)) }, done ? 'Continue' : 'Start', icon('arrow', 16))
    : h('a', { class: 'btn light', href: routeFor(unitPath(units[0] || model.sequence[0])) }, 'Review the course', icon('arrow', 16));
  const last = store.getLast();
  const lastMeta = last && last.path && model.pages.get(last.path);
  const hero = h(
    'section',
    { class: 'hero', 'aria-label': 'Continue learning' },
    h(
      'div',
      { class: 'hero-copy' },
      h('p', { class: 'hero-eyebrow' }, SITE_NAME),
      h('h1', {}, headline),
      h('p', { class: 'hero-line' }, line),
      h('div', { class: 'hero-actions' }, heroBtn, h('a', { class: 'btn ghost-light', href: routeFor('START-HERE.md') }, 'Start-here guide')),
      lastMeta ? h('p', { class: 'hero-last' }, 'Last opened: ', h('a', { href: routeFor(last.path) }, lastMeta.title || last.title || last.path)) : null
    ),
    html(
      '<svg class="hero-art" viewBox="0 0 220 160" aria-hidden="true" focusable="false">' +
        '<circle cx="150" cy="70" r="62" fill="rgba(255,255,255,.14)"/><circle cx="190" cy="132" r="26" fill="rgba(255,255,255,.18)"/><circle cx="48" cy="38" r="14" fill="rgba(255,255,255,.2)"/>' +
        '<rect x="62" y="34" width="116" height="86" rx="16" fill="#fff"/><rect x="62" y="34" width="116" height="20" rx="16" fill="#ffe3d3"/><rect x="62" y="44" width="116" height="10" fill="#ffe3d3"/>' +
        '<circle cx="76" cy="44" r="3.5" fill="#e8470f"/><circle cx="88" cy="44" r="3.5" fill="#f6a04b"/><circle cx="100" cy="44" r="3.5" fill="#c2260f"/>' +
        '<path d="M96 76l-14 14 14 14M144 76l14 14-14 14M126 70l-12 40" fill="none" stroke="#c2260f" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )
  );
  wrap.append(hero);

  // Progress card: one row per phase
  const rows = h('div', { class: 'prog-rows', tabindex: '0', role: 'region', 'aria-label': 'Progress by phase' });
  for (const phase of model.phases) {
    const t = phase.units.length;
    const d = phase.units.filter(unitDone).length;
    const nx = phase.units.find((u) => !unitDone(u)) || phase.units[0];
    const p = pctOf(d, t);
    rows.append(
      h(
        'a',
        { class: 'prog-row', href: routeFor(nx ? unitPath(nx) : phase.readme), title: d + ' of ' + t + ' done' },
        h('span', { class: 'num-badge' }, String(phase.id)),
        h('span', { class: 'prog-title' }, phase.title),
        h('span', { class: 'thin-bar', role: 'presentation' }, h('i', { style: 'width:' + p + '%' })),
        h('span', { class: 'pct-pill' }, p + '%')
      )
    );
  }
  const progressCard = h('section', { class: 'card dash-progress', 'aria-labelledby': 'h-progress' }, h('h2', { id: 'h-progress' }, 'Progress'), rows);

  // Donut card
  const legend = h(
    'ul',
    { class: 'legend' },
    h('li', {}, h('i', { class: 'dot d-done' }), 'Completed', h('b', {}, String(done))),
    h('li', {}, h('i', { class: 'dot d-prog' }), 'In progress', h('b', {}, String(inProg))),
    h('li', {}, h('i', { class: 'dot d-rest' }), 'Not started', h('b', {}, String(remaining - inProg)))
  );
  const donutCard = h(
    'section',
    { class: 'card dash-donut', 'aria-labelledby': 'h-overall' },
    h('h2', { id: 'h-overall' }, 'Overall completion'),
    donut(done, inProg, total),
    h('p', { class: 'donut-cap' }, done + ' done, ' + remaining + ' remaining'),
    legend
  );

  // Next up
  const nextList = h('ol', { class: 'nextup' });
  pending.slice(0, 3).forEach((u) => {
    nextList.append(
      h(
        'li',
        {},
        h(
          'a',
          { class: 'nextup-item', href: routeFor(unitPath(u)) },
          h('span', { class: 'num-badge sq' }, u.label),
          h('span', { class: 'nu-text' }, h('span', { class: 'nu-title' }, u.title), h('span', { class: 'nu-sub' }, unitLabel(u))),
          h('span', { class: 'nu-time' }, icon('clock', 14), unitTime(u)),
          icon('chevron', 18, 'nu-chev')
        )
      )
    );
  });
  const nextCard = h(
    'section',
    { class: 'card dash-next', 'aria-labelledby': 'h-next' },
    h('h2', { id: 'h-next' }, 'Next up'),
    pending.length ? nextList : stateCard('empty', 'All caught up', 'Every topic is marked done. Use the search box or the phase cards to revisit anything.')
  );
  const aboutCard = h(
    'section',
    { class: 'card dash-about', 'aria-labelledby': 'h-about' },
    h('h2', { id: 'h-about' }, 'How this works'),
    h(
      'p',
      {},
      'Read each lesson, run the examples right here in your browser, and practise with fifty problems per topic. Tick the checklists as you go; your progress is saved in this browser only, and you can export it from the menu at the top right.'
    ),
    h('ul', { class: 'chips' }, GUIDES.concat(CHEATSHEETS).map((g) => h('li', {}, h('a', { href: routeFor(g.path) }, g.title))))
  );
  const ws = store.weekStats();
  const weekCard = h(
    'section',
    { class: 'card dash-week', 'aria-labelledby': 'h-week' },
    h('h2', { id: 'h-week' }, 'This week'),
    h(
      'div',
      { class: 'week-stats' },
      h('p', { class: 'week-stat' }, h('b', {}, String(ws.week)), h('span', {}, ws.week === 1 ? 'topic finished in the last 7 days' : 'topics finished in the last 7 days')),
      h('p', { class: 'week-stat' }, h('b', {}, String(ws.streak)), h('span', {}, ws.streak === 1 ? 'day study streak' : 'day study streak (days in a row)'))
    )
  );
  wrap.append(h('div', { class: 'dash' }, progressCard, donutCard, nextCard, aboutCard, weekCard));

  // Phase cards
  wrap.append(h('h2', { class: 'section-h' }, 'The course'));
  const grid = h('div', { class: 'phases' });
  for (const phase of model.phases) {
    const t = phase.units.length;
    const d = phase.units.filter(unitDone).length;
    const next = phase.units.find((u) => !unitDone(u)) || phase.units[0];
    const label = !t ? 'Open' : d === 0 ? 'Start' : d === t ? 'Review' : 'Continue';
    const p = pctOf(d, t);
    grid.append(
      h(
        'article',
        { class: 'phase-card' },
        h('div', { class: 'pc-top' }, h('span', { class: 'num-badge' }, String(phase.id)), h('span', { class: 'pct-pill' }, p + '%')),
        h('h3', {}, phase.title),
        h('p', { class: 'why' }, phase.why),
        t ? h('div', { class: 'thin-bar', role: 'presentation' }, h('i', { style: 'width:' + p + '%' })) : null,
        h('p', { class: 'muted pc-count' }, t ? d + ' of ' + t + (phase.type === 'orientation' ? ' lessons' : ' topics') + ' done' : 'Overview'),
        h('a', { class: 'btn primary', href: routeFor(next ? unitPath(next) : phase.readme), 'aria-label': label + ' phase ' + phase.id + ': ' + phase.title }, label)
      )
    );
  }
  wrap.append(grid);

  if (model.tracks.length) {
    wrap.append(h('h2', { class: 'section-h' }, 'Python tracks'), h('p', { class: 'muted' }, 'Read, edit and run Python lessons in your browser, then build backend projects on your computer.'));
    const pyGrid = h('div', { class: 'phases' });
    for (const track of model.tracks) {
      const t = track.units.length;
      const d = track.units.filter(unitDone).length;
      const next = track.units.find((u) => !unitDone(u)) || track.units[0];
      const label = d === 0 ? 'Start' : d === t ? 'Review' : 'Continue';
      const p = pctOf(d, t);
      pyGrid.append(
        h(
          'article',
          { class: 'phase-card' },
          h('div', { class: 'pc-top' }, h('span', { class: 'num-badge' }, 'py'), h('span', { class: 'pct-pill' }, p + '%')),
          h('h3', {}, track.title),
          h('p', { class: 'why' }, track.why),
          h('div', { class: 'thin-bar', role: 'presentation' }, h('i', { style: 'width:' + p + '%' })),
          h('p', { class: 'muted pc-count' }, d + ' of ' + t + ' lessons done'),
          h('a', { class: 'btn primary', href: routeFor(next ? unitPath(next) : track.readme), 'aria-label': label + ' Python track: ' + track.title }, label)
        )
      );
    }
    wrap.append(pyGrid);
  }
  main.append(wrap, footer());
  highlightNav(null);
  currentPath = null;
}

function footer() {
  const f = h('footer', { class: 'site-footer' });
  const link = REPO_URL
    ? h('a', { href: REPO_URL, target: '_blank', rel: 'noopener noreferrer' }, 'GitHub repository')
    : h('span', { class: 'muted', title: 'Set REPO_URL in site/js/config.js' }, 'GitHub repository (link coming soon)');
  f.append(h('span', {}, SITE_NAME), ' · ', link, ' · ', h('span', { class: 'muted' }, 'Progress is stored only in this browser.'));
  return f;
}

function scrollToAnchor(anchor) {
  if (anchor) {
    const target = document.getElementById(anchor) || document.getElementById(decodeURIComponent(anchor));
    if (target) {
      if (target.closest('details')) target.closest('details').open = true;
      target.scrollIntoView();
      return;
    }
  }
  window.scrollTo(0, 0);
}

async function renderCode(path, meta, token) {
  const main = $('#content');
  const res = await fetchText(path);
  if (token !== navToken) return;
  noteAvailability(path, res.status !== 'missing');
  main.innerHTML = '';
  const article = h('article', { class: 'md' });
  main.append(pageHeader(path, meta));
  if (res.status === 'missing') {
    main.append(soonView(path, meta, 'file'));
    main.append(footer());
    document.title = 'Coming soon · ' + SITE_NAME;
    return;
  }
  if (res.status === 'error') {
    main.append(errorView(path, res.message), footer());
    return;
  }
  const name = path.split('/').pop();
  const isPy = name.endsWith('.py');
  const rawLink = h('a', { href: encodeURI(path), target: '_blank', rel: 'noopener' }, 'open the raw file');
  // A Python file runs in the browser only when curriculum.json says so; any other .py file (a project's code) is read-only.
  const pyRun = isPy && meta.item && meta.item.run === 'browser';
  article.append(h('h1', {}, name));
  if (!isPy) {
    article.append(h('p', { class: 'muted' }, 'A runnable file. Press Run to execute it here, or ', rawLink, ' to run it with Node on your computer.'));
  } else if (pyRun) {
    article.append(h('p', { class: 'muted' }, 'This Python runs right here in your browser. Change anything and press Run, or ', rawLink, ' to run it on your computer with python3. The first run downloads the Python runtime (about 10 MB, then it is cached).'));
  } else {
    const why = (meta.item && meta.item.why) || 'It is part of a project that needs installed libraries and a terminal.';
    article.append(
      h('p', { class: 'notice' }, 'This file does not run in the browser. ' + why + ' Run it on your computer: ', h('code', {}, 'python3 ' + name), ' (inside its folder), or ', rawLink, '. Setup steps are in the track overview and the project README.')
    );
  }
  const pre = h('pre', {}, h('code', { class: 'language-' + (isPy ? 'python' : 'js'), text: res.text.replace(/\n$/, '') }));
  const holder = h('div', {}, pre);
  article.append(holder);
  decorateCode(holder, { path, key: 'file', name, python: pyRun ? 'edit' : 'view' });
  main.append(article);
  const pn = pageNav(path);
  if (pn) main.append(pn);
  main.append(footer());
  document.title = name + ' · ' + SITE_NAME;
}

async function renderMarkdown(path, meta, token) {
  const main = $('#content');
  const res = await fetchText(path);
  if (token !== navToken) return null;
  noteAvailability(path, res.status !== 'missing');
  main.innerHTML = '';
  main.append(pageHeader(path, meta));
  if (res.status === 'missing') {
    const kind = meta && meta.kind === 'problems' ? 'practice problems' : meta && meta.kind === 'lesson' ? 'lesson' : meta && meta.kind === 'examples' ? 'examples' : 'page';
    main.append(soonView(path, meta, kind), footer());
    document.title = 'Coming soon · ' + SITE_NAME;
    return null;
  }
  if (res.status === 'error') {
    main.append(errorView(path, res.message), footer());
    return null;
  }
  const article = h('article', { class: 'md', id: 'article' });
  main.append(article);
  if (path.endsWith('/problems.md') && isProblemSet(res.text)) renderProblems(article, res.text, path);
  else renderDocument(article, res.text, path);
  const pn = pageNav(path);
  if (pn) main.append(pn);
  main.append(footer());
  const h1 = article.querySelector('h1');
  document.title = (h1 ? h1.textContent : (meta && meta.title) || path) + ' · ' + SITE_NAME;
  return h1 ? h1.textContent : meta && meta.title;
}

function parseHash() {
  const hash = location.hash;
  if (!hash.startsWith('#/') || hash.length <= 2) return { path: null };
  const rest = hash.slice(2);
  const i = rest.indexOf('#');
  let path;
  let anchor = '';
  try {
    path = decodeURIComponent(i < 0 ? rest : rest.slice(0, i));
    anchor = i < 0 ? '' : decodeURIComponent(rest.slice(i + 1));
  } catch (e) {
    path = i < 0 ? rest : rest.slice(0, i);
  }
  if (!path || path.includes('..')) return { path: null };
  return { path, anchor };
}

let firstRender = true;
async function render(force) {
  const token = ++navToken;
  const { path, anchor } = parseHash();
  closeNav();
  closeMenu();
  $('#content').classList.toggle('wide', path === null);
  if (path === null) {
    renderHome();
    window.scrollTo(0, 0);
    firstRender = false;
    return;
  }
  if (!force && path === currentPath && $('#article, #content .md')) {
    scrollToAnchor(anchor);
    return;
  }
  currentPath = path;
  const meta = model.pages.get(path) || { title: path.split('/').pop(), kind: 'doc' };
  highlightNav(path);
  const main = $('#content');
  main.setAttribute('aria-busy', 'true');
  // Fast local loads never show this; a slow connection gets a loading card instead of a stale page.
  const slow = setTimeout(() => {
    if (token === navToken) main.replaceChildren(stateCard('loading', 'Loading...', 'Fetching the page.'));
  }, 250);
  let title = null;
  if (path.endsWith('.md')) title = await renderMarkdown(path, meta, token);
  else if (path.endsWith('.js') || path.endsWith('.py')) {
    await renderCode(path, meta, token);
    title = meta.title;
  } else {
    main.innerHTML = '';
    main.append(stateCard('empty', 'Not a page', 'This file is not a lesson page.', h('a', { class: 'btn', href: encodeURI(path), target: '_blank', rel: 'noopener' }, 'Open the raw file ' + path)));
  }
  clearTimeout(slow);
  if (token !== navToken) return;
  main.removeAttribute('aria-busy');
  if (title) store.setLast(path, title);
  refreshProgressUI();
  scrollToAnchor(anchor);
  if (!firstRender) main.focus({ preventScroll: true });
  firstRender = false;
}

// ---------- header menus ----------
function openNav() {
  document.body.classList.add('nav-open');
  $('#menu-btn').setAttribute('aria-expanded', 'true');
}
function closeNav() {
  document.body.classList.remove('nav-open');
  const b = $('#menu-btn');
  if (b) b.setAttribute('aria-expanded', 'false');
}
function closeMenu() {
  const m = $('#progress-menu');
  if (m && !m.hidden) {
    m.hidden = true;
    $('#progress-btn').setAttribute('aria-expanded', 'false');
  }
}

// ---------- collapsible sidebar (desktop only; phones use the drawer) ----------
const COLLAPSE_KEY = 'jsdsa.sidebar';
const collapsed = () => document.body.classList.contains('nav-collapsed');
function applyCollapsed() {
  let v = false;
  try {
    v = localStorage.getItem(COLLAPSE_KEY) === 'collapsed';
  } catch (e) {
    v = false;
  }
  setCollapsed(v, true);
}
function setCollapsed(v, noSave) {
  document.body.classList.toggle('nav-collapsed', v);
  const b = $('#collapse-btn');
  if (b) {
    b.setAttribute('aria-pressed', String(v));
    b.setAttribute('aria-label', v ? 'Expand sidebar' : 'Collapse sidebar');
    b.title = v ? 'Expand sidebar' : 'Collapse sidebar';
    b.replaceChildren(icon(v ? 'chevrons-right' : 'chevrons-left', 18));
  }
  if (noSave) return;
  try {
    localStorage.setItem(COLLAPSE_KEY, v ? 'collapsed' : 'expanded');
  } catch (e) {
    /* ignore */
  }
}

function downloadProgress() {
  const blob = new Blob([JSON.stringify(store.exportData(), null, 2)], { type: 'application/json' });
  const url = URL.createObjectURL(blob);
  const a = h('a', { href: url, download: 'progress-' + new Date().toISOString().slice(0, 10) + '.json' });
  document.body.append(a);
  a.click();
  a.remove();
  setTimeout(() => URL.revokeObjectURL(url), 1000);
}

function setupHeader() {
  $('#site-name').textContent = SITE_NAME;
  $('#menu-btn').addEventListener('click', () => (document.body.classList.contains('nav-open') ? closeNav() : openNav()));
  $('#backdrop').addEventListener('click', closeNav);
  $('#collapse-btn').addEventListener('click', () => setCollapsed(!collapsed()));
  $('#nav').addEventListener('click', (e) => {
    if (e.target.closest('a')) closeNav();
  });
  $('#theme-btn').addEventListener('click', () => {
    const next = document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark';
    store.setTheme(next);
    applyTheme(next);
  });
  $('#progress-btn').addEventListener('click', (e) => {
    e.stopPropagation();
    const m = $('#progress-menu');
    m.hidden = !m.hidden;
    $('#progress-btn').setAttribute('aria-expanded', String(!m.hidden));
  });
  document.addEventListener('click', (e) => {
    if (!e.target.closest('#progress-menu') && !e.target.closest('#progress-btn')) closeMenu();
  });
  document.addEventListener('keydown', (e) => {
    if (e.key === 'Escape') {
      closeNav();
      if (!$('#progress-menu').hidden) {
        closeMenu();
        $('#progress-btn').focus();
      }
    }
  });
  const status = $('#menu-status');
  $('#export-btn').addEventListener('click', () => {
    downloadProgress();
    status.textContent = 'Progress downloaded.';
  });
  const file = $('#import-file');
  $('#import-btn').addEventListener('click', () => file.click());
  file.addEventListener('change', async () => {
    const f = file.files && file.files[0];
    file.value = '';
    if (!f) return;
    try {
      const obj = JSON.parse(await f.text());
      if (!confirm('Replace the progress saved in this browser with the contents of ' + f.name + '?')) return;
      const err = store.importData(obj);
      status.textContent = err || 'Progress imported.';
      if (!err) render(true);
    } catch (e) {
      status.textContent = 'That file could not be read as JSON.';
    }
  });
  $('#reset-btn').addEventListener('click', () => {
    if (!confirm('Erase all progress and saved code drafts in this browser? This cannot be undone.')) return;
    store.resetAll();
    status.textContent = 'Progress cleared.';
    render(true);
  });
  const repo = $('#repo-link');
  if (repo) {
    if (REPO_URL) {
      repo.href = REPO_URL;
    } else repo.remove();
  }
}

async function start() {
  applyTheme(document.documentElement.dataset.theme || 'light');
  applyCollapsed();
  document.title = SITE_NAME;
  setupHeader();
  try {
    model = await loadModel();
  } catch (e) {
    $('#content').innerHTML = '';
    $('#content').append(
      stateCard('error', 'Could not start the site', String(e.message || e), h('span', { class: 'muted' }, 'Open this page through a web server (for example GitHub Pages), not directly from the file system.'))
    );
    $('#nav').textContent = '';
    return;
  }
  buildSidebar();
  setupSearch(model);
  store.onChange(refreshProgressUI);
  window.addEventListener('hashchange', () => render(false));
  await render(true);
  refreshProgressUI();
}

start();
