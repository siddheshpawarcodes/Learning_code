'use strict';

const test = require('node:test');
const assert = require('node:assert/strict');
const md = require('../scripts/lib/markdown');
const { scanUnsafe, checkSyntax, normalizeOutput } = require('../scripts/lib/runner');

test('parseFences keeps a shorter fence inside a longer one as plain text', () => {
  const text = ['````text', '```js', 'not code', '```', '````', '', '```js', 'const a = 1;', '```'].join('\n');
  const fences = md.parseFences(text);
  assert.equal(fences.length, 2);
  assert.equal(fences[0].lang, 'text');
  assert.match(fences[0].code, /not code/);
  assert.equal(fences[1].lang, 'js');
  assert.equal(fences[1].code, 'const a = 1;');
});

test('parseFences removes the indentation of fences nested in list items', () => {
  const text = ['- **Starter code:**', '', '  ```js', '  function f() {', '    // TODO', '  }', '  ```'].join('\n');
  const [fence] = md.parseFences(text);
  assert.equal(fence.code, 'function f() {\n  // TODO\n}');
});

test('parseFences reports an unclosed fence', () => {
  const [fence] = md.parseFences('```js\nconst a = 1;\n');
  assert.equal(fence.closed, false);
});

test('parseHeadings ignores headings inside code fences and makes unique slugs', () => {
  const text = ['# Title', '```text', '# not a heading', '```', '## Same', '## Same'].join('\n');
  const headings = md.parseHeadings(text);
  assert.deepEqual(headings.map((h) => h.slug), ['title', 'same', 'same-1']);
});

test('slugify matches the GitHub style for typical headings', () => {
  assert.equal(md.slugify('A. Why this topic matters'), 'a-why-this-topic-matters');
  assert.equal(md.slugify('Problem 01: Name the Box'), 'problem-01-name-the-box');
  assert.equal(md.slugify('Using `let` and `const`'), 'using-let-and-const');
});

test('extractLinks skips code fences and inline code', () => {
  const text = ['See [lesson](./lesson.md#intro).', 'Not a link: `[x](./y.md)`.', '```text', '[z](./z.md)', '```'].join('\n');
  const links = md.extractLinks(text);
  assert.equal(links.length, 1);
  assert.equal(links[0].target, './lesson.md#intro');
});

test('scanUnsafe flags blocked APIs and accepts ordinary code', () => {
  assert.deepEqual(scanUnsafe('const total = 1 + 2;\nconsole.log(total);'), []);
  assert.ok(scanUnsafe("require('node:child_process')").length > 0);
  assert.ok(scanUnsafe('fs.writeFileSync("a", "b")').length > 0);
  assert.ok(scanUnsafe('eval("1+1")').length > 0);
  assert.ok(scanUnsafe('fetch("http://example.com")').length > 0);
  assert.deepEqual(scanUnsafe('const window = [1, 2]; console.log(window.length);'), []);
  assert.deepEqual(scanUnsafe('list.unlink(node); class Node { unlink(x) { return x; } }'), []);
  assert.ok(scanUnsafe("fs.unlink('a', () => {})").length > 0);
});

test('checkSyntax accepts valid code (including a top-level return) and rejects broken code', () => {
  assert.equal(checkSyntax('const a = 1; return a;'), null);
  assert.match(checkSyntax('function (') || '', /SyntaxError/);
});

test('normalizeOutput ignores trailing spaces and trailing blank lines', () => {
  assert.equal(normalizeOutput('a  \nb\n\n'), 'a\nb');
});
