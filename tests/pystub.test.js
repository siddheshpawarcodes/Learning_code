// The Python stubs shown under each JavaScript starter, and the naming rule the Python solution files share.
const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');

const load = () => import('../site/js/pystub.js');

test('snake turns camelCase into snake_case and protects Python keywords', async () => {
  const { snake } = await load();
  assert.equal(snake('reverseWithStack'), 'reverse_with_stack');
  assert.equal(snake('isBST'), 'is_bst');
  assert.equal(snake('parseHTMLTag'), 'parse_html_tag');
  assert.equal(snake('maxOf2'), 'max_of2');
  assert.equal(snake('from'), 'from_');
  assert.equal(snake('value'), 'value');
});

test('a function starter becomes a def with its TODO comments and pass', async () => {
  const { pythonStub } = await load();
  const stub = pythonStub('function nearestPositionOf(items, target, from = 0) {\n  // TODO: find it\n  return -1;\n}\n');
  assert.match(stub, /def nearest_position_of\(items, target, from_=0\):\n    # TODO: find it\n    pass/);
  assert.doesNotMatch(stub, /return -1/);
});

test('classes keep their name; methods get self, __init__, @property and snake_case names', async () => {
  const { pythonStub } = await load();
  const stub = pythonStub('class Stack {\n  constructor(limit = null) {\n    this.items = [];\n  }\n\n  get size() {\n    // TODO\n  }\n\n  toArray() {\n    return [];\n  }\n}\n');
  assert.match(stub, /class Stack:\n    def __init__\(self, limit=None\):\n        pass/);
  assert.match(stub, /@property\n    def size\(self\):\n        # TODO\n        pass/);
  assert.match(stub, /def to_array\(self\):/);
});

test('arrow functions, function expressions and unsafe defaults are handled', async () => {
  const { pythonStub } = await load();
  assert.match(pythonStub('const square = (number) => {\n  // TODO\n};\n'), /def square\(number\):\n    # TODO\n    pass/);
  assert.match(pythonStub('const half = n => n / 2;\n'), /def half\(n\):\n    pass/);
  assert.match(pythonStub('const f = function (a, b) {\n  // TODO\n};\n'), /def f\(a, b\):/);
  assert.match(pythonStub('function walk(node, seen = new Map(), list = []) {\n}\n'), /def walk\(node, seen=None, list=None\):/);
});

test('code with no function or class gives no stub, and loops inside a body are not translated', async () => {
  const { pythonStub } = await load();
  assert.equal(pythonStub('// TODO: write the declaration yourself\nconst x = 1;\n'), '');
  const stub = pythonStub('function f(a) {\n  for (const x of a) {\n    if (x) {\n      console.log(x);\n    }\n  }\n}\n');
  assert.doesNotMatch(stub, /console|for /);
  assert.match(stub, /def f\(a\):\n    pass/);
});

test('every starter in the course converts to Python that compiles (checked structurally)', async () => {
  const { pythonStub } = await load();
  const root = path.resolve(__dirname, '..');
  let blocks = 0;
  let stubs = 0;
  for (const phase of fs.readdirSync(root).filter((d) => /^0\d-/.test(d))) {
    for (const topic of fs.readdirSync(path.join(root, phase))) {
      const f = path.join(root, phase, topic, 'problems.md');
      if (!fs.existsSync(f)) continue;
      const parts = fs.readFileSync(f, 'utf8').split(/\n### Problem (\d+): /).slice(1);
      for (let i = 0; i < parts.length; i += 2) {
        const m = /- \*\*Starter code:\*\*\n\n\s*```js\n([\s\S]*?)```/.exec(parts[i + 1]);
        if (!m) continue;
        blocks++;
        const stub = pythonStub(m[1].split('\n').map((l) => (l.startsWith('  ') ? l.slice(2) : l)).join('\n'));
        if (!stub) continue;
        stubs++;
        // Every def/class header ends with a colon and is followed by an indented line; no JavaScript braces leak out.
        for (const line of stub.split('\n').filter((l) => !/^\s*#/.test(l))) {
          assert.doesNotMatch(line, /[{};]\s*$/, phase + '/' + topic + ' problem ' + parts[i] + ': ' + line);
          if (/^\s*(def|class) /.test(line)) assert.match(line, /:$/, line);
        }
      }
    }
  }
  assert.ok(blocks >= 3900 && stubs >= blocks - 20, 'found ' + blocks + ' starters, ' + stubs + ' stubs');
});
