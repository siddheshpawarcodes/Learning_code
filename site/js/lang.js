// Which language the learner is following: 'js' (the JavaScript and DSA course) or 'py' (the Python tracks).
// The choice is a preference, not progress, so it lives under its own storage keys and is not part of the
// progress export. Nothing here touches the DOM, so it can be unit-tested in Node.

export const LANGS = [
  { id: 'js', name: 'JavaScript', abbr: 'JS' },
  { id: 'py', name: 'Python', abbr: 'Py' },
];

const LANG_KEY = 'jsdsa.lang';
const CHOSEN_KEY = 'jsdsa.lang.chosen';
const memory = {};

function read(key) {
  try {
    const v = localStorage.getItem(key);
    return v == null ? memory[key] || null : v;
  } catch (e) {
    return memory[key] || null;
  }
}

function write(key, value) {
  memory[key] = value;
  try {
    localStorage.setItem(key, value);
  } catch (e) {
    /* storage blocked: the choice lasts until the page is closed */
  }
}

export const isLang = (v) => v === 'js' || v === 'py';

// The language to show. Defaults to JavaScript, because that is the original course and the one most links point at.
export function getLang() {
  const v = read(LANG_KEY);
  return isLang(v) ? v : 'js';
}

// True once the learner has picked a language on purpose (a click, not a link that opened a Python lesson).
export function hasChosenLang() {
  return read(CHOSEN_KEY) === '1';
}

// chosen = true for a deliberate pick. Opening a link to a lesson in the other language also switches the
// language, but without marking it as chosen, so a first-time visitor still sees the picker on the home page.
export function setLang(lang, chosen) {
  if (!isLang(lang)) return;
  write(LANG_KEY, lang);
  if (chosen) write(CHOSEN_KEY, '1');
}

// Which language a page belongs to, from its path alone: 'py', 'js', or null for shared pages (the
// course overview, START-HERE, the complexity reference...) that should not change the language.
export function langOfPath(path) {
  if (!path) return null;
  if (path.startsWith('python/') || path === 'cheatsheets/python-reference.md') return 'py';
  // Problem sets can be solved in either language, so opening one never switches the language.
  if (/^\d\d-[^/]+\/\d\d-[^/]+\/problems\.md$/.test(path)) return null;
  if (/^\d\d-[^/]+\//.test(path) || path.startsWith('assessments/') || path.startsWith('javascript/') || path === 'cheatsheets/javascript-reference.md') return 'js';
  return null;
}
