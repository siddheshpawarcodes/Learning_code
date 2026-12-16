#!/usr/bin/env node
'use strict';

// Validates the whole learning repository (or a single topic).
//
//   node scripts/validate-project.js                      structure and static checks, whole project
//   node scripts/validate-project.js --run                also execute examples, solutions and verified outputs
//   node scripts/validate-project.js --topic <name> --run one topic (key, folder name, or folder path)
//   node scripts/validate-project.js --require-complete   fail when any topic is still missing
//
// Options: --root <dir>  --concurrency <n>  --timeout <ms>  --verbose
//
// Problems are counted from explicit "### Problem NN:" headings and solutions from
// "### Solution NN:" headings. Nothing is counted by substring search.

const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const { loadCurriculum, checkManifest } = require('./lib/curriculum');
const md = require('./lib/markdown');
const { scanUnsafe, checkSyntax, runProgram, runPool, normalizeOutput } = require('./lib/runner');

const LESSON_SECTIONS = [
  ['A', 'Why this topic matters'],
  ['B', 'Prerequisites'],
  ['C', 'Explanation from zero'],
  ['D', 'Syntax and rules'],
  ['E', 'Code examples'],
  ['F', 'Manual dry runs'],
  ['G', 'Common mistakes'],
  ['H', 'Guided exercises'],
  ['I', 'Practice problems'],
  ['J', 'Mastery checklist'],
  ['K', 'Revision'],
];

const PROBLEM_FILE_SECTIONS = [
  'Learning objectives',
  'The concept in brief',
  'Syntax and important rules',
  'Worked examples',
  'How to use this file',
  'Problem map',
  'Problems',
  'Self-assessment checklist',
  'Solutions and Explanations',
];

const PROBLEM_FIELDS = [
  'Difficulty',
  'Concepts',
  'Problem description',
  'Input',
  'Output',
  'Constraints',
  'Example',
  'Explanation',
  'Hints',
  'Starter code',
  'Practice status',
];

const SOLUTION_LABELS = [
  'Approach',
  'Dry run',
  'Time complexity',
  'Space complexity',
  'Edge cases',
  'Additional test',
];

const BANNED_PHRASES = [
  { pattern: /\bobviously\b/i, message: 'avoid "obviously": explain the reasoning instead' },
  { pattern: /\b(?:is|are|it's|that's|this is|so) (?:really |very |so |pretty )?(?:easy|trivial)\b(?!\s+to\b)/i, message: 'avoid calling things easy or trivial: explain the reasoning instead' },
  { pattern: /\btrivially\b/i, message: 'avoid "trivially": explain the reasoning instead' },
  { pattern: /\bsimply do\b|\bjust do\b/i, message: 'avoid "simply do"/"just do": explain the step instead' },
];

const SORT_BY_HAND = new Set(['elementary-sorts', 'merge-sort', 'quicksort', 'counting-sort']);

const PLACEHOLDER_PATTERN = /INSERT-(?:PROBLEMS|SOLUTIONS)|\bTBD\b|lorem ipsum|add more (?:questions|problems)|left as an exercise|\[\s*placeholder\s*\]/i;

// ---------------------------------------------------------------- reporting

class Report {
  constructor() {
    this.errors = [];
    this.warnings = [];
    this.jobs = [];
    this.pending = [];
    this.topicStats = new Map();
    this.executed = { passed: 0, failed: 0 };
    this.staticBlocks = 0;
  }

  error(scope, file, line, message) {
    this.errors.push({ scope, file, line, message });
  }

  warn(scope, file, line, message) {
    this.warnings.push({ scope, file, line, message });
  }

  stats(scope) {
    if (!this.topicStats.has(scope)) {
      this.topicStats.set(scope, { problems: 0, solutions: 0, jobs: 0, passed: 0 });
    }
    return this.topicStats.get(scope);
  }
}

// ---------------------------------------------------------------- arguments

function parseArgs(argv) {
  const args = {
    run: false,
    requireComplete: false,
    verbose: false,
    topic: null,
    root: path.resolve(__dirname, '..'),
    concurrency: Math.max(1, Math.min(8, os.cpus().length)),
    timeoutMs: 10000,
  };
  for (let i = 0; i < argv.length; i += 1) {
    const arg = argv[i];
    if (arg === '--run') args.run = true;
    else if (arg === '--require-complete') args.requireComplete = true;
    else if (arg === '--verbose') args.verbose = true;
    else if (arg === '--topic') args.topic = argv[++i];
    else if (arg === '--root') args.root = path.resolve(argv[++i]);
    else if (arg === '--concurrency') args.concurrency = Number(argv[++i]) || args.concurrency;
    else if (arg === '--timeout') args.timeoutMs = Number(argv[++i]) || args.timeoutMs;
    else if (arg === '--help' || arg === '-h') {
      console.log(fs.readFileSync(__filename, 'utf8').split('\n').slice(3, 14).map((l) => l.replace(/^\/\/ ?/, '')).join('\n'));
      process.exit(0);
    } else {
      console.error('Unknown option: ' + arg);
      process.exit(2);
    }
  }
  return args;
}

// ---------------------------------------------------------------- small helpers

function readText(file) {
  return fs.readFileSync(file, 'utf8');
}

function exists(file) {
  return fs.existsSync(file);
}

function relative(ctx, file) {
  return path.relative(ctx.root, file).split(path.sep).join('/');
}

function sliceLines(lines, start, end) {
  return lines.slice(start - 1, end);
}

function topicIsPresent(ctx, topic) {
  const dir = path.join(ctx.root, topic.dir);
  return exists(dir) && fs.readdirSync(dir).filter((name) => !name.startsWith('.')).length > 0;
}

function walkMarkdown(directory, found) {
  for (const entry of fs.readdirSync(directory, { withFileTypes: true })) {
    if (['node_modules', '.git', 'my-practice', 'fixtures'].includes(entry.name) || entry.name.startsWith('.')) {
      continue;
    }
    const full = path.join(directory, entry.name);
    if (entry.isDirectory()) {
      walkMarkdown(full, found);
    } else if (entry.name.endsWith('.md')) {
      found.push(full);
    }
  }
  return found;
}

// ---------------------------------------------------------------- code block checks

// Registers a block for static checks and, when `kind` is given, for execution.
function checkCode(ctx, scope, file, line, code, kind, expected) {
  const { report } = ctx;
  report.staticBlocks += 1;
  const rel = relative(ctx, file);
  const syntaxProblem = checkSyntax(code, rel + ':' + line);
  if (syntaxProblem) {
    report.error(scope, rel, line, 'JavaScript syntax error: ' + syntaxProblem);
    return false;
  }
  if (!kind) {
    return true;
  }
  const unsafe = scanUnsafe(code);
  if (unsafe.length > 0) {
    report.error(scope, rel, line, 'block would be executed but ' + unsafe.join('; '));
    return false;
  }
  report.jobs.push({ scope, file: rel, line, code, kind, expected });
  return true;
}

// Finds js blocks immediately followed by an output block.
function verifiedPairs(text, fences) {
  const lines = md.splitLines(text);
  const pairs = [];
  for (let i = 0; i + 1 < fences.length; i += 1) {
    const current = fences[i];
    const next = fences[i + 1];
    if (current.lang !== 'js' || next.lang !== 'output') {
      continue;
    }
    const between = sliceLines(lines, current.endLine + 1, next.startLine - 1);
    if (between.every((line) => line.trim() === '')) {
      pairs.push({ source: current, expected: next.code });
    }
  }
  return pairs;
}

// Syntax-checks every js block in a markdown file, schedules verified pairs, and
// schedules every js block under headings that match `runUnder` (for example the solutions).
function checkMarkdownCode(ctx, scope, file, text, options) {
  const settings = options || {};
  const fences = md.parseFences(text);
  const pairs = verifiedPairs(text, fences);
  const pairedSources = new Set(pairs.map((pair) => pair.source));
  const lines = md.splitLines(text);
  const headings = md.parseHeadings(text);

  const runRanges = [];
  if (settings.runUnder) {
    headings.forEach((heading, index) => {
      if (settings.runUnder.test(heading.text)) {
        runRanges.push(md.sectionRange(headings, index, lines.length));
      }
    });
  }
  const inRunRange = (line) => runRanges.some((range) => line > range.start && line <= range.end);

  for (const fence of fences) {
    if (!fence.closed) {
      ctx.report.error(scope, relative(ctx, file), fence.startLine, 'code fence is never closed');
    }
    if (fence.lang !== 'js') {
      continue;
    }
    if (pairedSources.has(fence)) {
      const pair = pairs.find((candidate) => candidate.source === fence);
      checkCode(ctx, scope, file, fence.startLine, fence.code, 'verified', pair.expected);
    } else if (inRunRange(fence.startLine)) {
      checkCode(ctx, scope, file, fence.startLine, fence.code, settings.runKind || 'solution');
    } else {
      checkCode(ctx, scope, file, fence.startLine, fence.code, null);
    }
  }
}

function scanProse(ctx, scope, file, text) {
  const lines = md.splitLines(text);
  const inFence = md.fencedLineSet(text);
  lines.forEach((line, index) => {
    if (inFence.has(index + 1)) {
      return;
    }
    for (const rule of BANNED_PHRASES) {
      if (rule.pattern.test(line)) {
        ctx.report.error(scope, relative(ctx, file), index + 1, rule.message);
      }
    }
    if (PLACEHOLDER_PATTERN.test(line)) {
      ctx.report.error(scope, relative(ctx, file), index + 1, 'placeholder text found: ' + line.trim().slice(0, 60));
    }
  });
}

// ---------------------------------------------------------------- lesson.md

function validateLesson(ctx, topic, file) {
  const { report } = ctx;
  const scope = topic.dir;
  const rel = relative(ctx, file);
  const text = readText(file);
  const lines = md.splitLines(text);
  const headings = md.parseHeadings(text);

  if (!headings.some((heading) => heading.level === 1)) {
    report.error(scope, rel, 1, 'lesson needs a level-1 title');
  }
  const head = lines.slice(0, 15).join('\n');
  if (!head.includes('](./problems.md)')) {
    report.error(scope, rel, 1, 'the header block must link to [problems](./problems.md)');
  }
  if (!head.includes('](./examples.js)')) {
    report.error(scope, rel, 1, 'the header block must link to [examples.js](./examples.js)');
  }

  const h2 = headings.filter((heading) => heading.level === 2);
  const located = {};
  let previousLine = 0;
  for (const [letter, title] of LESSON_SECTIONS) {
    const heading = h2.find((candidate) => new RegExp('^' + letter + '\\.\\s*' + title, 'i').test(candidate.text));
    if (!heading) {
      report.error(scope, rel, 1, 'missing section "## ' + letter + '. ' + title + '"');
      continue;
    }
    if (heading.line < previousLine) {
      report.error(scope, rel, heading.line, 'section ' + letter + ' is out of order');
    }
    previousLine = heading.line;
    located[letter] = md.sectionRange(headings, headings.indexOf(heading), lines.length);
  }

  const subheadings = (letter, pattern) => {
    const range = located[letter];
    if (!range) return [];
    return headings.filter((heading) => heading.level === 3 && heading.line > range.start && heading.line <= range.end && pattern.test(heading.text));
  };
  const sectionText = (letter) => {
    const range = located[letter];
    return range ? sliceLines(lines, range.start, range.end).join('\n') : '';
  };

  if (subheadings('E', /^Example\s+\d+/i).length < 3) {
    report.error(scope, rel, located.E ? located.E.start : 1, 'section E needs at least 3 "### Example N: ..." headings');
  }
  if (subheadings('F', /^Dry run\s+\d+/i).length < 2) {
    report.error(scope, rel, located.F ? located.F.start : 1, 'section F needs at least 2 "### Dry run N: ..." headings');
  }
  if (subheadings('G', /^Mistake\s+\d+/i).length < 5) {
    report.error(scope, rel, located.G ? located.G.start : 1, 'section G needs at least 5 "### Mistake N: ..." headings');
  }
  if (subheadings('H', /^Guided exercise\s+\d+/i).length < 3) {
    report.error(scope, rel, located.H ? located.H.start : 1, 'section H needs at least 3 "### Guided exercise N: ..." headings');
  }
  if ((sectionText('H').match(/<details>/g) || []).length < 3) {
    report.error(scope, rel, located.H ? located.H.start : 1, 'section H needs a <details> answer for each guided exercise');
  }
  if (located.I && !sectionText('I').includes('](./problems.md')) {
    report.error(scope, rel, located.I.start, 'section I must link to ./problems.md');
  }
  if ((sectionText('J').match(/^\s*- \[ \]/gm) || []).length < 6) {
    report.error(scope, rel, located.J ? located.J.start : 1, 'section J needs at least 6 "- [ ]" checklist items');
  }
  for (const needed of ['Recap', 'Rules to remember', 'Self-test']) {
    if (located.K && subheadings('K', new RegExp('^' + needed, 'i')).length === 0) {
      report.error(scope, rel, located.K.start, 'section K needs a "### ' + needed + '" heading');
    }
  }
  if ((sectionText('K').match(/<details>/g) || []).length < 5) {
    report.error(scope, rel, located.K ? located.K.start : 1, 'section K self-test needs 5 questions, each with a <details> answer');
  }
  if (located.K && !/\*\*Previous:\*\*[\s\S]*\*\*Next:\*\*/.test(sectionText('K'))) {
    report.error(scope, rel, located.K.start, 'section K must end with a "**Previous:** ... · **Next:** ..." footer');
  }

  const words = md.countWords(md.proseOnly(text));
  if (words < 1500) {
    report.error(scope, rel, 1, 'lesson is too short: ' + words + ' words of prose (minimum 1500)');
  } else if (words > 7000) {
    report.warn(scope, rel, 1, 'lesson is long: ' + words + ' words of prose (target 3000-4500, warning above 7000); trim repetition');
  }

  scanProse(ctx, scope, file, text);
  checkMarkdownCode(ctx, scope, file, text, null);
  checkClassUsage(ctx, topic, file, text);
}

// Classes are introduced in the dynamic-array topic; earlier topics must not rely on them.
function checkClassUsage(ctx, topic, file, text) {
  const classTopic = ctx.topics.find((candidate) => candidate.key === 'arrays-and-dynamic-arrays');
  if (!classTopic || topic.globalIndex >= classTopic.globalIndex) {
    return;
  }
  for (const fence of md.parseFences(text)) {
    if (fence.lang === 'js' && /^\s*class\s+\w+/m.test(fence.code)) {
      ctx.report.error(topic.dir, relative(ctx, file), fence.startLine, 'uses "class" before it is taught (arrays-and-dynamic-arrays)');
    }
  }
}

// ---------------------------------------------------------------- problems.md

function expectedDifficulty(ctx, number) {
  const band = ctx.manifest.difficultyBands.find((candidate) => number >= candidate.from && number <= candidate.to);
  return band ? band.label : null;
}

function parseFields(blockLines) {
  const fields = new Map();
  const duplicates = [];
  let current = null;
  blockLines.forEach((line, index) => {
    const match = /^- \*\*([A-Za-z ]+):\*\*\s*(.*)$/.exec(line);
    if (match && PROBLEM_FIELDS.includes(match[1])) {
      current = { label: match[1], offset: index, lines: [match[2]] };
      if (fields.has(match[1])) {
        duplicates.push(match[1]);
      }
      fields.set(match[1], current);
    } else if (current) {
      current.lines.push(line);
    }
  });
  return { fields, duplicates };
}

function stripComments(code) {
  return code.replace(/\/\*[\s\S]*?\*\//g, '').replace(/(^|[^:])\/\/.*$/gm, '$1');
}

function functionNames(rawCode) {
  const code = stripComments(rawCode);
  const names = [];
  const patterns = [
    /function\s+([A-Za-z_$][\w$]*)/g,
    /class\s+([A-Za-z_$][\w$]*)/g,
    /(?:const|let)\s+([A-Za-z_$][\w$]*)\s*=\s*(?:async\s*)?(?:\([^)]*\)|[A-Za-z_$][\w$]*)\s*=>/g,
  ];
  for (const pattern of patterns) {
    let match = pattern.exec(code);
    while (match) {
      names.push(match[1]);
      match = pattern.exec(code);
    }
  }
  return names;
}

function validateProblems(ctx, topic, file) {
  const { report, manifest } = ctx;
  const scope = topic.dir;
  const rel = relative(ctx, file);
  const text = readText(file);
  const lines = md.splitLines(text);
  const headings = md.parseHeadings(text);
  const stats = report.stats(scope);
  const total = manifest.problemsPerTopic;

  const title = headings.find((heading) => heading.level === 1);
  if (!title || !/50 Practice Problems/.test(title.text)) {
    report.error(scope, rel, 1, 'title must be "# <Topic title>: 50 Practice Problems"');
  }

  // Required second-level sections, in order, with Solutions last.
  const h2 = headings.filter((heading) => heading.level === 2);
  const ranges = {};
  let previousLine = 0;
  for (const name of PROBLEM_FILE_SECTIONS) {
    const heading = h2.find((candidate) => candidate.text.toLowerCase() === name.toLowerCase());
    if (!heading) {
      report.error(scope, rel, 1, 'missing section "## ' + name + '"');
      continue;
    }
    if (heading.line < previousLine) {
      report.error(scope, rel, heading.line, 'section "' + name + '" is out of order');
    }
    previousLine = heading.line;
    ranges[name] = md.sectionRange(headings, headings.indexOf(heading), lines.length);
  }
  if (h2.length > 0 && h2[h2.length - 1].text.toLowerCase() !== 'solutions and explanations') {
    report.error(scope, rel, h2[h2.length - 1].line, 'the solutions must be the last section of the file');
  }

  const inRange = (name, line) => ranges[name] && line > ranges[name].start && line <= ranges[name].end;
  const workedExamples = headings.filter((heading) => heading.level === 3 && /^Worked Example\s+\d+/i.test(heading.text) && inRange('Worked examples', heading.line));
  if (workedExamples.length < 2) {
    report.error(scope, rel, ranges['Worked examples'] ? ranges['Worked examples'].start : 1, 'needs at least 2 "### Worked Example N: ..." headings');
  }

  // Problems.
  const problems = collectNumbered(ctx, scope, rel, headings, 'Problem', (line) => inRange('Problems', line), total);
  const solutions = collectNumbered(ctx, scope, rel, headings, 'Solution', (line) => inRange('Solutions and Explanations', line), total);
  stats.problems = problems.valid;
  stats.solutions = solutions.valid;

  // Problem map table.
  if (ranges['Problem map']) {
    const rows = [];
    for (const line of sliceLines(lines, ranges['Problem map'].start, ranges['Problem map'].end)) {
      const match = /^\|\s*(\d+)\s*\|\s*(.+?)\s*\|\s*(.+?)\s*\|/.exec(line);
      if (match) {
        rows.push({ number: Number(match[1]), title: match[2], difficulty: match[3] });
      }
    }
    if (rows.length !== total) {
      report.error(scope, rel, ranges['Problem map'].start, 'problem map has ' + rows.length + ' rows, expected ' + total);
    }
    for (const row of rows) {
      const problem = problems.byNumber.get(row.number);
      if (!problem) continue;
      if (row.title !== problem.title) {
        report.error(scope, rel, ranges['Problem map'].start, 'problem map title for ' + row.number + ' ("' + row.title + '") does not match the heading ("' + problem.title + '")');
      }
    }
  }

  // Each problem block.
  const starterNames = new Map();
  const nameOwners = new Map();
  for (const problem of problems.list) {
    const range = md.sectionRange(headings, headings.indexOf(problem.heading), lines.length, 3);
    const blockLines = sliceLines(lines, range.start, range.end);
    const label = 'Problem ' + String(problem.number).padStart(2, '0');
    const fail = (message) => report.error(scope, rel, problem.heading.line, label + ': ' + message);
    const { fields, duplicates } = parseFields(blockLines);

    for (const duplicate of duplicates) fail('field "' + duplicate + '" appears twice');
    for (const field of PROBLEM_FIELDS) {
      if (!fields.has(field)) {
        fail('missing "- **' + field + ':**" (top-level bullet in the exact format from docs/authoring-guide.md)');
      }
    }
    const fieldText = (name) => (fields.has(name) ? fields.get(name).lines.join('\n').trim() : '');
    for (const field of ['Concepts', 'Problem description', 'Input', 'Output', 'Constraints', 'Explanation']) {
      if (fields.has(field) && fieldText(field).length < 5) {
        fail('"' + field + '" is empty');
      }
    }

    const wanted = expectedDifficulty(ctx, problem.number);
    const written = fieldText('Difficulty').split('\n')[0].replace(/[*`]/g, '').trim();
    if (fields.has('Difficulty') && written !== wanted) {
      fail('difficulty is "' + written + '" but problems ' + bandText(ctx, problem.number) + ' must be "' + wanted + '"');
    }

    if (fields.has('Example') && md.parseFences(fieldText('Example')).length === 0) {
      fail('"Example" needs a fenced code block with sample input and output');
    }
    if (fields.has('Hints')) {
      const hints = fieldText('Hints');
      for (const n of [1, 2, 3]) {
        const match = new RegExp('\\*\\*Hint ' + n + ':\\*\\*\\s*(\\S[^\\n]{6,})').exec(hints);
        if (!match) fail('missing a non-empty "**Hint ' + n + ':**"');
      }
    }
    if (fields.has('Practice status') && !/- \[ \]/.test(fieldText('Practice status'))) {
      fail('"Practice status" needs "- [ ]" checkboxes');
    }
    if (fields.has('Starter code')) {
      const starter = md.parseFences(fieldText('Starter code')).find((fence) => fence.lang === 'js');
      if (!starter) {
        fail('"Starter code" needs a ```js block');
      } else {
        if (!/\bTODO\b/.test(starter.code)) fail('starter code needs a TODO comment');
        const names = functionNames(starter.code);
        starterNames.set(problem.number, names);
        for (const name of names) {
          if (!nameOwners.has(name)) nameOwners.set(name, []);
          nameOwners.get(name).push(problem.number);
        }
        if (/^\s*class\s+\w+/m.test(starter.code)) {
          const classTopic = ctx.topics.find((candidate) => candidate.key === 'arrays-and-dynamic-arrays');
          if (classTopic && topic.globalIndex < classTopic.globalIndex) {
            fail('starter code uses "class" before it is taught');
          }
        }
      }
    }
  }
  for (const [name, owners] of nameOwners) {
    // Shared helper classes (ListNode, DoublyNode, ...) are repeated on purpose; only functions must be unique.
    if (owners.length > 1 && /^[a-z_$]/.test(name)) {
      report.warn(scope, rel, 1, 'function/class name "' + name + '" is used by problems ' + owners.join(', ') + ' (use unique names)');
    }
  }

  // Each solution block.
  for (const solution of solutions.list) {
    const range = md.sectionRange(headings, headings.indexOf(solution.heading), lines.length, 3);
    const blockLines = sliceLines(lines, range.start, range.end);
    const blockText = blockLines.join('\n');
    const prose = md.proseOnly(blockText);
    const label = 'Solution ' + String(solution.number).padStart(2, '0');
    const fail = (message) => report.error(scope, rel, solution.heading.line, label + ': ' + message);

    const problem = problems.byNumber.get(solution.number);
    if (problem && problem.title !== solution.title) {
      fail('title "' + solution.title + '" does not match Problem ' + solution.number + ' ("' + problem.title + '")');
    }
    for (const name of SOLUTION_LABELS) {
      if (!new RegExp('\\*\\*' + name + '(?:\\s*\\((?:[^()]|\\([^()]*\\))*\\))?:\\*\\*').test(prose)) {
        fail('missing "**' + name + ':**" (an optional parenthetical such as "**' + name + ' (note):**" is allowed)');
      }
    }
    const dryRun = /\*\*Dry run(?:\s*\((?:[^()]|\([^()]*\))*\))?:\*\*([\s\S]*?)(?=\*\*(?:Approach|Time complexity|Space complexity|Edge cases|Additional test)(?:\s*\((?:[^()]|\([^()]*\))*\))?:\*\*|$)/.exec(prose);
    if (dryRun && dryRun[1].trim().length < 30) {
      fail('the dry run is empty or too short');
    }

    const jsBlocks = md.parseFences(blockText).filter((fence) => fence.lang === 'js');
    if (jsBlocks.length === 0) {
      fail('needs a ```js code block');
      continue;
    }
    const primary = jsBlocks[0].code;
    const assertions = (primary.match(/\bassert(?:\.\w+)?\s*\(/g) || []).length;
    if (assertions < 3) {
      fail('the first code block needs at least 3 assertions (found ' + assertions + ')');
    }
    for (const block of jsBlocks) {
      if (/\bTODO\b/.test(block.code)) {
        fail('solution code still contains a TODO');
      }
    }
    // Topics that teach sorting by hand must not lean on the built-in sort. Using it only as a
    // test oracle is fine, so this is a warning to review, not an error.
    if (SORT_BY_HAND.has(topic.key) && jsBlocks.some((block) => /\.(?:sort|toSorted)\s*\(/.test(stripComments(block.code)))) {
      report.warn(scope, rel, solution.heading.line, label + ': uses the built-in sort in a topic that teaches sorting by hand (acceptable only as a test oracle)');
    }
    const names = starterNames.get(solution.number) || [];
    if (names.length > 0 && !names.some((name) => primary.includes(name))) {
      report.warn(scope, rel, solution.heading.line, label + ': solution does not use the starter code name "' + names[0] + '"');
    }
  }

  scanProse(ctx, scope, file, text);
  checkMarkdownCode(ctx, scope, file, text, { runUnder: /^Solutions and Explanations$/i, runKind: 'solution' });
  checkClassUsage(ctx, topic, file, text);
}

function bandText(ctx, number) {
  const band = ctx.manifest.difficultyBands.find((candidate) => number >= candidate.from && number <= candidate.to);
  return band.from + '-' + band.to;
}

// Collects "### <Word> NN: title" headings inside a section and checks 01..total.
function collectNumbered(ctx, scope, rel, headings, word, inSection, total) {
  const { report } = ctx;
  const list = [];
  const byNumber = new Map();
  const pattern = new RegExp('^' + word + '\\s+(\\d+)\\s*:\\s*(.*)$');
  for (const heading of headings) {
    if (heading.level !== 3 || !inSection(heading.line)) {
      continue;
    }
    const match = pattern.exec(heading.text);
    if (!match) {
      if (new RegExp('^' + word + '\\b', 'i').test(heading.text)) {
        report.error(scope, rel, heading.line, 'malformed heading "' + heading.text + '" (expected "### ' + word + ' NN: Title")');
      }
      continue;
    }
    const number = Number(match[1]);
    if (match[1].length !== 2) {
      report.error(scope, rel, heading.line, word + ' number must have two digits: "' + heading.text + '"');
    }
    if (!match[2].trim()) {
      report.error(scope, rel, heading.line, word + ' ' + match[1] + ' has no title');
    }
    if (byNumber.has(number)) {
      report.error(scope, rel, heading.line, word + ' ' + match[1] + ' appears more than once');
      continue;
    }
    const entry = { number, title: match[2].trim(), heading };
    byNumber.set(number, entry);
    list.push(entry);
  }
  const missing = [];
  for (let n = 1; n <= total; n += 1) {
    if (!byNumber.has(n)) missing.push(n);
  }
  if (missing.length > 0) {
    report.error(scope, rel, 1, word.toLowerCase() + 's missing: ' + compressRanges(missing) + ' (expected 01-' + String(total).padStart(2, '0') + ')');
  }
  const outOfRange = list.filter((entry) => entry.number < 1 || entry.number > total);
  for (const entry of outOfRange) {
    report.error(scope, rel, entry.heading.line, word + ' ' + entry.number + ' is outside 1-' + total);
  }
  const numbers = list.map((entry) => entry.number);
  for (let i = 1; i < numbers.length; i += 1) {
    if (numbers[i] < numbers[i - 1]) {
      report.error(scope, rel, list[i].heading.line, word + ' ' + numbers[i] + ' appears after ' + numbers[i - 1] + ' (out of order)');
      break;
    }
  }
  const titles = new Map();
  for (const entry of list) {
    const key = entry.title.toLowerCase();
    if (titles.has(key)) {
      report.error(scope, rel, entry.heading.line, word + ' title "' + entry.title + '" duplicates ' + word + ' ' + titles.get(key));
    }
    titles.set(key, entry.number);
  }
  return { list, byNumber, valid: list.filter((entry) => entry.number >= 1 && entry.number <= total).length };
}

function compressRanges(numbers) {
  const parts = [];
  let start = numbers[0];
  let previous = numbers[0];
  for (let i = 1; i <= numbers.length; i += 1) {
    if (numbers[i] === previous + 1) {
      previous = numbers[i];
      continue;
    }
    parts.push(start === previous ? String(start) : start + '-' + previous);
    start = numbers[i];
    previous = numbers[i];
  }
  return parts.join(', ');
}

// ---------------------------------------------------------------- one topic

function validateTopic(ctx, topic) {
  const { report } = ctx;
  const dir = path.join(ctx.root, topic.dir);
  const files = {
    lesson: path.join(dir, 'lesson.md'),
    problems: path.join(dir, 'problems.md'),
    examples: path.join(dir, 'examples.js'),
  };
  for (const [name, file] of Object.entries(files)) {
    if (!exists(file)) {
      report.error(topic.dir, topic.dir + '/', 1, 'missing ' + path.basename(file));
    }
  }
  const unexpected = fs.readdirSync(dir).filter((name) => !['lesson.md', 'problems.md', 'examples.js'].includes(name) && !name.startsWith('.'));
  for (const name of unexpected) {
    report.warn(topic.dir, topic.dir + '/' + name, 1, 'unexpected file in topic folder');
  }
  if (exists(files.lesson)) validateLesson(ctx, topic, files.lesson);
  if (exists(files.problems)) validateProblems(ctx, topic, files.problems);
  if (exists(files.examples)) {
    const code = readText(files.examples);
    if (!/\bassert\b/.test(code)) {
      report.warn(topic.dir, relative(ctx, files.examples), 1, 'examples.js should assert the claims the lesson makes');
    }
    checkCode(ctx, topic.dir, files.examples, 1, code, 'example');
  }
}

// ---------------------------------------------------------------- project-wide checks

function validateProject(ctx) {
  const { report, manifest } = ctx;
  for (const problem of checkManifest(manifest, ctx.topics)) {
    report.error('project', 'curriculum.json', 1, problem);
  }
  for (const file of manifest.supportFiles) {
    if (!exists(path.join(ctx.root, file))) {
      report.error('project', file, 1, 'required project file is missing');
    }
  }
  // Phase folders: README, plus orientation files for phase 0.
  for (const phase of manifest.phases) {
    const readme = path.join(ctx.root, phase.dir, 'README.md');
    if (!exists(readme)) {
      report.error('project', phase.dir + '/README.md', 1, 'phase README is missing');
    }
    for (const name of phase.files || []) {
      const file = path.join(ctx.root, phase.dir, name);
      if (!exists(file)) {
        report.error('project', phase.dir + '/' + name, 1, 'orientation file is missing');
        continue;
      }
      if (name.endsWith('.js')) {
        checkCode(ctx, 'project', file, 1, readText(file), 'example');
      } else if (name.endsWith('.md') && name !== 'README.md') {
        const text = readText(file);
        const words = md.countWords(md.proseOnly(text));
        if (words < 600) {
          report.error('project', phase.dir + '/' + name, 1, 'orientation lesson is too short (' + words + ' words, minimum 600)');
        }
      }
    }
    const checkpoint = path.join(ctx.root, 'assessments', 'phase-' + phase.id + '-checkpoint.md');
    if (!exists(checkpoint)) {
      report.error('project', 'assessments/phase-' + phase.id + '-checkpoint.md', 1, 'phase checkpoint is missing');
    }
  }
  // Tracks: each track folder needs a README, and every listed lesson file must exist.
  // (The Python code itself is checked by python/run_all.py in its own workflow.)
  for (const track of manifest.tracks || []) {
    if (!exists(path.join(ctx.root, track.dir, 'README.md'))) {
      report.error('project', track.dir + '/README.md', 1, 'track README is missing');
    }
    for (const item of track.items || []) {
      const name = typeof item === 'string' ? item : item.file;
      if (!exists(path.join(ctx.root, track.dir, name))) {
        report.error('project', track.dir + '/' + name, 1, 'track file is missing');
      }
      if (typeof item === 'object' && item.for && !exists(path.join(ctx.root, item.for, 'problems.md'))) {
        report.error('project', track.dir + '/' + name, 1, 'solutions file names "' + item.for + '" but that topic has no problems.md');
      }
    }
  }
  // Tests folder.
  const testsDir = path.join(ctx.root, 'tests');
  if (!exists(testsDir) || fs.readdirSync(testsDir).filter((name) => name.endsWith('.test.js')).length === 0) {
    report.error('project', 'tests/', 1, 'tests/ needs at least one *.test.js file');
  }

  // Every markdown file: code checks. Assessment answer keys are executed.
  for (const file of walkMarkdown(ctx.root, [])) {
    const rel = relative(ctx, file);
    if (/^\d\d-[^/]+\/\d\d-[^/]+\/(lesson|problems)\.md$/.test(rel)) {
      continue; // topic files are handled per topic
    }
    const text = readText(file);
    const inAssessments = rel.startsWith('assessments/');
    checkMarkdownCode(ctx, 'project', file, text, inAssessments ? { runUnder: /answer key/i, runKind: 'answer-key' } : null);
    if (!rel.startsWith('docs/')) {
      scanProse(ctx, 'project', file, text);
    }
  }
}

// Paths that are part of the plan but may not be written yet: pending topics, phase
// READMEs, orientation files, checkpoints and the support files from curriculum.json.
function plannedPathChecker(ctx) {
  const exact = new Set(ctx.manifest.supportFiles);
  for (const phase of ctx.manifest.phases) {
    exact.add(phase.dir + '/README.md');
    exact.add('assessments/phase-' + phase.id + '-checkpoint.md');
    for (const name of phase.files || []) exact.add(phase.dir + '/' + name);
  }
  // A topic that is missing any of its three files counts as not written yet (it may be mid-authoring).
  const isComplete = (topic) => ['lesson.md', 'problems.md', 'examples.js'].every((name) => exists(path.join(ctx.root, topic.dir, name)));
  const pendingPrefixes = ctx.topics.filter((topic) => !isComplete(topic)).map((topic) => topic.dir + '/');
  return (absolutePath) => {
    const rel = relative(ctx, absolutePath);
    return exact.has(rel) || pendingPrefixes.some((prefix) => rel.startsWith(prefix));
  };
}

function validateLinks(ctx) {
  const isPlanned = plannedPathChecker(ctx);
  const scopeFor = (rel) => {
    const owner = ctx.topics.find((topic) => rel.startsWith(topic.dir + '/'));
    return owner ? owner.dir : 'links';
  };
  const headingCache = new Map();
  const slugsFor = (file) => {
    if (!headingCache.has(file)) {
      headingCache.set(file, new Set(md.parseHeadings(readText(file)).map((heading) => heading.slug)));
    }
    return headingCache.get(file);
  };
  const files = walkMarkdown(ctx.root, []);
  const selectedPrefix = ctx.topicFilter ? ctx.topicFilter.dir + '/' : null;
  for (const file of files) {
    const rel = relative(ctx, file);
    if (selectedPrefix && !rel.startsWith(selectedPrefix)) {
      continue;
    }
    for (const link of md.extractLinks(readText(file))) {
      const target = link.target;
      if (/^[a-z][a-z0-9+.-]*:/i.test(target) || target.startsWith('<')) {
        continue;
      }
      const [rawPath, rawAnchor] = target.split('#');
      let destination = file;
      if (rawPath) {
        destination = path.resolve(path.dirname(file), decodeURIComponent(rawPath));
        if (!destination.startsWith(ctx.root)) {
          ctx.report.error(scopeFor(rel), rel, link.line, 'link leaves the project: ' + target);
          continue;
        }
        if (!exists(destination)) {
          if (isPlanned(destination) && !ctx.args.requireComplete) {
            ctx.report.warn('links', rel, link.line, 'link to a file that is planned but not written yet: ' + target);
          } else {
            ctx.report.error(scopeFor(rel), rel, link.line, 'broken link: ' + target);
          }
          continue;
        }
      }
      if (rawAnchor && destination.endsWith('.md') && fs.statSync(destination).isFile()) {
        if (!slugsFor(destination).has(decodeURIComponent(rawAnchor).toLowerCase())) {
          ctx.report.error(scopeFor(rel), rel, link.line, 'link anchor not found: ' + target);
        }
      }
    }
  }
}

function validateAssessmentIndex(ctx) {
  const file = path.join(ctx.root, 'assessments', 'phase-assessments.md');
  if (!exists(file)) return;
  const text = readText(file);
  for (const phase of ctx.manifest.phases) {
    if (!text.includes('phase-' + phase.id + '-checkpoint.md')) {
      ctx.report.error('project', 'assessments/phase-assessments.md', 1, 'index does not link to phase-' + phase.id + '-checkpoint.md');
    }
  }
}

// ---------------------------------------------------------------- execution

async function executeJobs(ctx) {
  const { report, args } = ctx;
  const tasks = report.jobs.map((job) => async () => {
    const result = await runProgram(job.code, { timeoutMs: args.timeoutMs });
    const stats = report.stats(job.scope);
    stats.jobs += 1;
    const where = job.file + ':' + job.line;
    if (result.timedOut) {
      report.error(job.scope, job.file, job.line, job.kind + ' block timed out after ' + args.timeoutMs + ' ms');
      report.executed.failed += 1;
      return;
    }
    if (result.exitCode !== 0) {
      const detail = (result.stderr || result.stdout).trim().split('\n').slice(0, 6).join(' | ');
      report.error(job.scope, job.file, job.line, job.kind + ' block exited with code ' + result.exitCode + ': ' + detail.slice(0, 400));
      report.executed.failed += 1;
      return;
    }
    if (job.kind === 'verified') {
      const actual = normalizeOutput(result.stdout);
      const expected = normalizeOutput(job.expected);
      if (actual !== expected) {
        report.error(job.scope, job.file, job.line, 'printed output does not match the following output block\n      expected: ' + JSON.stringify(expected.slice(0, 200)) + '\n      actual:   ' + JSON.stringify(actual.slice(0, 200)));
        report.executed.failed += 1;
        return;
      }
    }
    stats.passed += 1;
    report.executed.passed += 1;
    if (args.verbose) console.log('  ok  ' + where + ' (' + job.kind + ', ' + result.ms + ' ms)');
  });
  await runPool(tasks, args.concurrency);
}

// ---------------------------------------------------------------- output

function printReport(ctx, selected) {
  const { report, args, topics } = ctx;
  const byScope = new Map();
  for (const item of report.errors) {
    if (!byScope.has(item.scope)) byScope.set(item.scope, []);
    byScope.get(item.scope).push(item);
  }

  console.log('');
  console.log('Topics');
  console.log('------');
  let complete = 0;
  let withErrors = 0;
  for (const topic of selected) {
    const stats = report.stats(topic.dir);
    if (report.pending.includes(topic)) {
      console.log('  [pending]  ' + topic.dir);
      continue;
    }
    const errors = (byScope.get(topic.dir) || []).length;
    const full = stats.problems === ctx.manifest.problemsPerTopic && stats.solutions === ctx.manifest.problemsPerTopic;
    if (errors === 0 && full) {
      complete += 1;
    } else {
      withErrors += 1;
    }
    const executed = args.run ? '  blocks run ' + stats.passed + '/' + stats.jobs : '';
    console.log('  [' + (errors === 0 ? ' ok ' : 'FAIL') + ']     ' + topic.dir + '  problems ' + stats.problems + '/' + ctx.manifest.problemsPerTopic + '  solutions ' + stats.solutions + '/' + ctx.manifest.problemsPerTopic + executed);
  }

  const showAll = args.verbose || args.topic;
  let printed = 0;
  const limit = showAll ? Infinity : 12;
  if (report.errors.length > 0) {
    console.log('');
    console.log('Errors (' + report.errors.length + ')');
    console.log('------');
    for (const [scope, items] of byScope) {
      console.log('  ' + scope);
      for (const item of items) {
        if (printed >= limit) break;
        console.log('    ' + item.file + ':' + item.line + '  ' + item.message);
        printed += 1;
      }
      if (printed >= limit) {
        console.log('    ... more errors hidden (use --topic <name> or --verbose to see them all)');
        break;
      }
    }
  }
  if (report.warnings.length > 0) {
    console.log('');
    console.log('Warnings (' + report.warnings.length + ')' + (showAll ? '' : ' (showing 8; use --verbose for all)'));
    for (const item of report.warnings.slice(0, showAll ? undefined : 8)) {
      console.log('    ' + item.file + ':' + item.line + '  ' + item.message);
    }
  }

  const totalProblems = selected.reduce((sum, topic) => sum + report.stats(topic.dir).problems, 0);
  const totalSolutions = selected.reduce((sum, topic) => sum + report.stats(topic.dir).solutions, 0);
  console.log('');
  console.log('Summary');
  console.log('-------');
  console.log('  Topics defined:              ' + topics.length + (ctx.topicFilter ? ' (checking ' + selected.length + ')' : ''));
  console.log('  Topics complete and valid:   ' + complete);
  console.log('  Topics with errors:          ' + withErrors);
  console.log('  Topics pending (no files):   ' + report.pending.length);
  console.log('  Problems found (valid 01-50):  ' + totalProblems + ' of ' + selected.length * ctx.manifest.problemsPerTopic + ' required for the checked topics');
  console.log('  Solutions found (valid 01-50): ' + totalSolutions);
  console.log('  Code blocks syntax-checked:  ' + report.staticBlocks);
  if (args.run) {
    console.log('  Code blocks executed:        ' + (report.executed.passed + report.executed.failed) + ' (' + report.executed.passed + ' passed, ' + report.executed.failed + ' failed)');
  } else {
    console.log('  Code blocks executed:        0 (pass --run to execute examples, solutions and verified outputs)');
  }
  console.log('  Errors: ' + report.errors.length + '   Warnings: ' + report.warnings.length);
}

// ---------------------------------------------------------------- main

async function main() {
  const args = parseArgs(process.argv.slice(2));
  const { manifest, topics } = loadCurriculum(args.root);
  const report = new Report();
  const ctx = { root: args.root, args, manifest, topics, report, topicFilter: null };

  let selected = topics;
  if (args.topic) {
    const wanted = args.topic.replace(/\/+$/, '');
    selected = topics.filter((topic) => topic.key === wanted || topic.dir === wanted || topic.dir.endsWith('/' + wanted) || topic.dir.split('/')[1] === wanted);
    if (selected.length === 0) {
      console.error('No topic matches "' + args.topic + '".');
      process.exit(2);
    }
    ctx.topicFilter = selected[0];
  }

  for (const topic of selected) {
    if (topicIsPresent(ctx, topic)) {
      validateTopic(ctx, topic);
    } else {
      report.pending.push(topic);
      if (args.requireComplete || args.topic) {
        report.error(topic.dir, topic.dir + '/', 1, 'topic has no files yet');
      }
    }
  }
  if (!args.topic) {
    validateProject(ctx);
    validateAssessmentIndex(ctx);
  }
  validateLinks(ctx);

  if (args.run) {
    console.log('Running ' + report.jobs.length + ' code blocks (concurrency ' + args.concurrency + ')...');
    await executeJobs(ctx);
  }

  printReport(ctx, selected);
  const failed = report.errors.length > 0 || (args.requireComplete && report.pending.length > 0);
  process.exit(failed ? 1 : 0);
}

main().catch((error) => {
  console.error(error);
  process.exit(2);
});
