'use strict';

// Tests for the validator itself. They build a small synthetic project in a temporary folder
// and check that well-formed content passes and each kind of defect is reported.
// Run with: node --test "tests/*.test.js"

const test = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { spawnSync } = require('node:child_process');

const VALIDATOR = path.resolve(__dirname, '..', 'scripts', 'validate-project.js');

const CURRICULUM = {
  project: 'fixture',
  problemsPerTopic: 50,
  difficultyBands: [
    { from: 1, to: 20, label: 'Beginner' },
    { from: 21, to: 30, label: 'Basic' },
    { from: 31, to: 40, label: 'Intermediate' },
    { from: 41, to: 50, label: 'Medium' },
  ],
  phases: [
    {
      id: 1,
      dir: '01-demo',
      title: 'Demo',
      type: 'practice',
      why: 'fixture',
      topics: [
        { key: 'demo-topic', title: 'Demo Topic', level: 0, hours: 1, prerequisites: [], scope: 'fixture', avoid: '' },
      ],
    },
  ],
  supportFiles: [],
};

function difficultyFor(number) {
  if (number <= 20) return 'Beginner';
  if (number <= 30) return 'Basic';
  if (number <= 40) return 'Intermediate';
  return 'Medium';
}

function pad(number) {
  return String(number).padStart(2, '0');
}

function buildLesson(options) {
  const filler = 'This sentence explains one idea in plain English so the lesson has enough real prose to count as a full lesson. ';
  const example = (n, out) => '### Example ' + n + ': Sum ' + n + '\n\n```js\nconsole.log(' + n + ' + 2);\n```\n\n```output\n' + out + '\n```\n\n';
  let text = '# Demo Topic\n\n';
  text += '> **Phase 1 · Topic 1 of 1 · Level 0 · Estimated time: 1 hour**\n';
  text += '> **Prerequisites:** None, this is the first lesson\n';
  text += '> **Practice:** [50 problems](./problems.md) · **Runnable examples:** [examples.js](./examples.js)\n\n';
  text += '## A. Why this topic matters\n\nIt matters.\n\n## B. Prerequisites\n\nNone.\n\n';
  text += '## C. Explanation from zero\n\n' + filler.repeat(90) + '\n\n## D. Syntax and rules\n\nRules.\n\n';
  text += '## E. Code examples\n\n' + example(1, '3') + example(2, options.wrongOutput ? '5' : '4') + example(3, '5');
  text += '## F. Manual dry runs\n\n### Dry run 1: One\n\nStep.\n\n### Dry run 2: Two\n\nStep.\n\n';
  text += '## G. Common mistakes\n\n';
  for (let n = 1; n <= 5; n += 1) text += '### Mistake ' + n + ': Thing ' + n + '\n\nExplained.\n\n';
  text += '## H. Guided exercises\n\n';
  for (let n = 1; n <= 3; n += 1) text += '### Guided exercise ' + n + ': Do ' + n + '\n\nTry it.\n\n<details><summary>Check your answer</summary>\nAnswer.\n</details>\n\n';
  text += '## I. Practice problems\n\nGo to the [50 problems](./problems.md).' + (options.brokenLink ? ' See [missing](./nope.md).' : '') + '\n\n';
  text += '## J. Mastery checklist\n\n';
  for (let n = 1; n <= 6; n += 1) text += '- [ ] I can do thing ' + n + '.\n';
  text += '\n## K. Revision\n\n### Recap\n\nRecap.\n\n### Rules to remember\n\n- Rule.\n\n### Self-test\n\n';
  for (let n = 1; n <= 5; n += 1) text += n + '. Question ' + n + '?\n\n<details><summary>Answer</summary>\nAnswer ' + n + '.\n</details>\n\n';
  text += '**Previous:** none · **Next:** none\n';
  return text;
}

function buildProblems(options) {
  let text = '# Demo Topic: 50 Practice Problems\n\n> **Topic:** [lesson](./lesson.md)\n\n';
  text += '## Learning objectives\n\n- Learn.\n\n## The concept in brief\n\nBrief.\n\n## Syntax and important rules\n\nRules.\n\n';
  text += '## Worked examples\n\n### Worked Example 1: One\n\nText.\n\n### Worked Example 2: Two\n\nText.\n\n';
  text += '## How to use this file\n\nAttempt first.\n\n## Problem map\n\n| # | Title | Difficulty | Skill practised |\n|---|---|---|---|\n';
  const numbers = [];
  for (let n = 1; n <= 50; n += 1) {
    if (options.skipProblem === n) continue;
    numbers.push(n);
  }
  for (const n of numbers) text += '| ' + pad(n) + ' | Add Numbers ' + pad(n) + ' | ' + difficultyFor(n) + ' | adding |\n';
  text += '\n## Problems\n\n';
  for (const n of numbers) {
    const shownNumber = options.duplicateProblem === n ? n - 1 : n;
    const difficulty = options.wrongDifficulty === n ? 'Medium' : difficultyFor(n);
    text += '### Problem ' + pad(shownNumber) + ': Add Numbers ' + pad(n) + '\n\n';
    text += '- **Difficulty:** ' + difficulty + '\n- **Concepts:** addition\n';
    text += '- **Problem description:** Add two numbers together and return the result.\n';
    text += '- **Input:** two numbers a and b\n- **Output:** their sum\n- **Constraints:** small integers\n';
    text += '- **Example:**\n\n  ```text\n  Input: add' + pad(n) + '(1, 2)\n  Output: 3\n  ```\n\n';
    text += '- **Explanation:** one plus two is three.\n';
    text += '- **Hints:**\n  - **Hint 1:** Think about the plus sign.\n  - **Hint 2:** Use the plus operator.\n  - **Hint 3:** Return a + b.\n';
    text += '- **Starter code:**\n\n  ```js\n  function add' + pad(n) + '(a, b) {\n    // TODO: return the sum\n  }\n  ```\n\n';
    text += '- **Practice status:**\n  - [ ] Attempted\n\n';
  }
  text += '## Self-assessment checklist\n\n- [ ] I can add.\n\n## Solutions and Explanations\n\n';
  for (const n of numbers) {
    const asserts = options.failingSolution === n ? 'assert.equal(add' + pad(n) + '(1, 2), 4);' : 'assert.equal(add' + pad(n) + '(1, 2), 3);';
    const unsafe = options.unsafeSolution === n ? "const cp = require('child_process');\n" : '';
    text += '### Solution ' + pad(n) + ': Add Numbers ' + pad(n) + '\n\n```js\nconst assert = require(\'node:assert/strict\');\n' + unsafe;
    text += 'function add' + pad(n) + '(a, b) {\n  return a + b;\n}\n' + asserts + '\nassert.equal(add' + pad(n) + '(0, 0), 0);\nassert.equal(add' + pad(n) + '(-1, 1), 0);\n```\n\n';
    text += '**Approach:** Add the two numbers.\n\n**Dry run:** With a = 1 and b = 2 the function computes 1 + 2 and returns 3.\n\n';
    text += '**Time complexity:** O(1).\n\n**Space complexity:** O(1).\n\n**Edge cases:** Zero and negative numbers.\n\n**Additional test:** add(-1, 1) returns 0.\n\n';
  }
  if (options.marker) text += '<!-- INSERT-SOLUTIONS -->\n';
  return text;
}

function makeProject(options) {
  const settings = options || {};
  const root = fs.mkdtempSync(path.join(os.tmpdir(), 'jsdsa-fixture-'));
  fs.writeFileSync(path.join(root, 'curriculum.json'), JSON.stringify(CURRICULUM));
  const topicDir = path.join(root, '01-demo', '01-demo-topic');
  fs.mkdirSync(topicDir, { recursive: true });
  fs.writeFileSync(path.join(topicDir, 'lesson.md'), buildLesson(settings));
  fs.writeFileSync(path.join(topicDir, 'problems.md'), buildProblems(settings));
  fs.writeFileSync(path.join(topicDir, 'examples.js'), "const assert = require('node:assert/strict');\nassert.equal(1 + 1, 2);\nconsole.log('ok');\n");
  return root;
}

function validate(root, extraArgs) {
  const env = Object.assign({}, process.env);
  if (process.versions.electron) env.ELECTRON_RUN_AS_NODE = '1';
  const result = spawnSync(process.execPath, [VALIDATOR, '--root', root, '--topic', 'demo-topic'].concat(extraArgs || []), { encoding: 'utf8', env });
  return { status: result.status, output: result.stdout + result.stderr };
}

function withProject(options, fn) {
  const root = makeProject(options);
  try {
    return fn(root);
  } finally {
    fs.rmSync(root, { recursive: true, force: true });
  }
}

test('a well-formed topic passes structure checks', () => {
  withProject({}, (root) => {
    const result = validate(root);
    assert.equal(result.status, 0, result.output);
    assert.match(result.output, /problems 50\/50\s+solutions 50\/50/);
  });
});

test('a well-formed topic passes when every code block is executed', () => {
  withProject({}, (root) => {
    const result = validate(root, ['--run']);
    assert.equal(result.status, 0, result.output);
    assert.match(result.output, /0 failed/);
  });
});

test('a missing problem is reported by number', () => {
  withProject({ skipProblem: 7 }, (root) => {
    const result = validate(root);
    assert.equal(result.status, 1);
    assert.match(result.output, /problems missing: 7/);
    assert.match(result.output, /solutions missing: 7/);
  });
});

test('a duplicated problem number is reported', () => {
  withProject({ duplicateProblem: 12 }, (root) => {
    const result = validate(root);
    assert.equal(result.status, 1);
    assert.match(result.output, /Problem 11 appears more than once/);
  });
});

test('difficulty outside the required band is reported', () => {
  withProject({ wrongDifficulty: 3 }, (root) => {
    const result = validate(root);
    assert.equal(result.status, 1);
    assert.match(result.output, /difficulty is "Medium" but problems 1-20 must be "Beginner"/);
  });
});

test('a solution with a failing assertion is caught when running', () => {
  withProject({ failingSolution: 9 }, (root) => {
    const result = validate(root, ['--run']);
    assert.equal(result.status, 1);
    assert.match(result.output, /solution block exited with code 1/);
  });
});

test('a solution using a blocked API is refused', () => {
  withProject({ unsafeSolution: 4 }, (root) => {
    const result = validate(root, ['--run']);
    assert.equal(result.status, 1);
    assert.match(result.output, /would be executed but requires a blocked module/);
  });
});

test('wrong expected output in a lesson example is caught', () => {
  withProject({ wrongOutput: true }, (root) => {
    const result = validate(root, ['--run']);
    assert.equal(result.status, 1);
    assert.match(result.output, /printed output does not match/);
  });
});

test('a broken relative link is reported', () => {
  withProject({ brokenLink: true }, (root) => {
    const result = validate(root);
    assert.equal(result.status, 1);
    assert.match(result.output, /broken link: \.\/nope\.md/);
  });
});

test('a leftover insert marker is reported as a placeholder', () => {
  withProject({ marker: true }, (root) => {
    const result = validate(root);
    assert.equal(result.status, 1);
    assert.match(result.output, /placeholder text found/);
  });
});
