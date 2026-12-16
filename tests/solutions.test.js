// Every course topic that has a Python solutions file must answer ALL of its practice problems, under the names the
// Python stubs use. This is what keeps the "Solve it in JavaScript or Python" promise honest as topics are added.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const { loadCurriculum } = require('../scripts/lib/curriculum');

const root = path.resolve(__dirname, '..');
const { manifest } = loadCurriculum(root);
const solutions = [];
for (const track of manifest.tracks || []) {
  for (const item of track.items) {
    if (typeof item === 'object' && item.for) solutions.push({ track, item, file: path.join(root, track.dir, item.file) });
  }
}

test('at least one topic has Python solutions', () => {
  assert.ok(solutions.length >= 1);
});

for (const { item, file } of solutions) {
  test('Python solutions for ' + item.for + ' cover every problem', async () => {
    const { pythonStub } = await import('../site/js/pystub.js');
    const problems = fs.readFileSync(path.join(root, item.for, 'problems.md'), 'utf8').split(/\n### Problem (\d+): /).slice(1);
    const python = fs.readFileSync(file, 'utf8');

    // Section headers look like "# ---- 05 Title" or "# ---- 01, 02, 03 -- Title": together they must name 1..N.
    const covered = new Set();
    for (const line of python.split('\n')) {
      const m = /^# ---- ((?:\d\d)(?:, \d\d)*)\b/.exec(line);
      if (m) for (const n of m[1].split(', ')) covered.add(Number(n));
    }
    const missing = [];
    const expectedNames = new Set();
    for (let i = 0; i < problems.length; i += 2) {
      const n = Number(problems[i]);
      if (!covered.has(n)) missing.push(n);
      const starter = /- \*\*Starter code:\*\*\n\n\s*```js\n([\s\S]*?)```/.exec(problems[i + 1]);
      if (!starter) continue;
      const stub = pythonStub(starter[1].split('\n').map((l) => (l.startsWith('  ') ? l.slice(2) : l)).join('\n'));
      for (const m of stub.matchAll(/^(?:def|class) (\w+)/gm)) expectedNames.add(m[1]);
    }
    assert.deepEqual(missing, [], 'problems without a section: ' + missing.join(', '));

    const defined = new Set([...python.matchAll(/^(?:def|class) (\w+)/gm)].map((m) => m[1]));
    const absent = [...expectedNames].filter((name) => !defined.has(name));
    assert.deepEqual(absent, [], 'names the stubs use but the solutions file does not define: ' + absent.join(', '));
  });
}
