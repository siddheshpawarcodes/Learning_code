'use strict';

// The language switch decides which course a page belongs to from its path alone.

const test = require('node:test');
const assert = require('node:assert/strict');
const path = require('node:path');
const { pathToFileURL } = require('node:url');

const load = () => import(pathToFileURL(path.resolve(__dirname, '../site/js/lang.js')).href);

test('Python pages and the Python cheat sheet belong to Python', async () => {
  const { langOfPath } = await load();
  assert.equal(langOfPath('python/README.md'), 'py');
  assert.equal(langOfPath('python/STUDY-PLAN.md'), 'py');
  assert.equal(langOfPath('python/00-getting-started/01_your_first_programs.py'), 'py');
  assert.equal(langOfPath('cheatsheets/python-reference.md'), 'py');
});

test('phase folders, assessments and the JavaScript cheat sheet belong to JavaScript', async () => {
  const { langOfPath } = await load();
  assert.equal(langOfPath('00-getting-started/02-setup-and-first-program.md'), 'js');
  assert.equal(langOfPath('03-javascript-for-dsa/01-functions-in-depth/lesson.md'), 'js');
  assert.equal(langOfPath('assessments/phase-assessments.md'), 'js');
  assert.equal(langOfPath('cheatsheets/javascript-reference.md'), 'js');
});

test('shared pages do not change the language', async () => {
  const { langOfPath } = await load();
  for (const shared of ['README.md', 'START-HERE.md', 'STUDY-PLAN.md', 'cheatsheets/dsa-patterns.md', 'cheatsheets/complexity-reference.md', '', null, undefined]) {
    assert.equal(langOfPath(shared), null, String(shared));
  }
});

test('every page the manifest lists maps to the language of its section', async () => {
  const { langOfPath } = await load();
  const { loadCurriculum } = require('../scripts/lib/curriculum');
  const { manifest } = loadCurriculum(path.resolve(__dirname, '..'));
  for (const track of manifest.tracks) for (const item of track.items) {
    const file = typeof item === 'string' ? item : item.file;
    assert.equal(langOfPath(track.dir + '/' + file), track.lang === 'js' ? 'js' : 'py', track.dir + '/' + file);
  }
  for (const phase of manifest.phases) assert.equal(langOfPath(phase.dir + '/README.md'), 'js', phase.dir);
});

test('getLang defaults to JavaScript and ignores values it does not know', async () => {
  const { getLang, setLang, hasChosenLang, isLang } = await load();
  assert.equal(getLang(), 'js');
  assert.equal(hasChosenLang(), false);
  setLang('rust', true); // not a language: ignored
  assert.equal(getLang(), 'js');
  setLang('py', false); // a link opened a Python page: remembered, but not a deliberate choice
  assert.equal(getLang(), 'py');
  assert.equal(hasChosenLang(), false);
  setLang('py', true);
  assert.equal(hasChosenLang(), true);
  assert.equal(isLang('js') && isLang('py') && !isLang('c'), true);
});

test('javascript/ pages belong to the JavaScript language', async () => {
  const { langOfPath } = await load();
  assert.equal(langOfPath('javascript/README.md'), 'js');
  assert.equal(langOfPath('javascript/02-async-javascript/02_promises.js'), 'js');
});

test('problem sets are shared pages: opening one never switches the language', async () => {
  const { langOfPath } = await load();
  assert.equal(langOfPath('05-data-structures/04-stacks/problems.md'), null);
  assert.equal(langOfPath('05-data-structures/04-stacks/lesson.md'), 'js');
});
