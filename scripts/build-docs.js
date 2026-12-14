#!/usr/bin/env node
'use strict';

// Regenerates the parts of the documentation that are derived from curriculum.json,
// so topic lists, study schedules and the progress tracker never drift out of date.
//
//   node scripts/build-docs.js                 refresh generated blocks (never touches your ticked tracker)
//   node scripts/build-docs.js --force-tracker also rebuild PROGRESS-TRACKER.md (this clears your ticks!)
//
// Generated blocks sit between <!-- BEGIN:name --> and <!-- END:name --> markers.

const fs = require('node:fs');
const path = require('node:path');
const { loadCurriculum } = require('./lib/curriculum');

const root = path.resolve(__dirname, '..');
const { manifest, topics } = loadCurriculum(root);
const forceTracker = process.argv.includes('--force-tracker');

const WEEKLY_STUDY_DAYS = 5;
const HOURS_PER_STUDY_DAY = 1.5;
const WEEK_CAPACITY = WEEKLY_STUDY_DAYS * HOURS_PER_STUDY_DAY;
const PASS_ONE_SHARE = 0.6;
const GROUP_SIZE = 4;
const CHECKPOINT_HOURS = 4;
const PHASE_ZERO_HOURS = 6;

function exists(relative) {
  return fs.existsSync(path.join(root, relative));
}

// A topic counts as written when it has all three files and 50 numbered solutions.
// (Full correctness is checked by scripts/validate-project.js, not here.)
function isWritten(topic) {
  if (!(exists(topic.dir + '/lesson.md') && exists(topic.dir + '/problems.md') && exists(topic.dir + '/examples.js'))) {
    return false;
  }
  const text = fs.readFileSync(path.join(root, topic.dir, 'problems.md'), 'utf8');
  const solutions = text.match(/^### Solution \d\d:/gm) || [];
  return solutions.length === manifest.problemsPerTopic;
}

function replaceBlock(relativeFile, name, content) {
  const file = path.join(root, relativeFile);
  if (!fs.existsSync(file)) {
    return false;
  }
  const text = fs.readFileSync(file, 'utf8');
  const begin = '<!-- BEGIN:' + name + ' -->';
  const end = '<!-- END:' + name + ' -->';
  const beginAt = text.indexOf(begin);
  const endAt = text.indexOf(end);
  if (beginAt === -1 || endAt === -1 || endAt < beginAt) {
    return false;
  }
  const updated = text.slice(0, beginAt + begin.length) + '\n' + content.trim() + '\n' + text.slice(endAt);
  if (updated !== text) {
    fs.writeFileSync(file, updated);
  }
  return true;
}

function topicTitleLink(topic, fromDir) {
  const target = fromDir ? './' + path.posix.relative(fromDir, topic.dir) : topic.dir;
  return '[' + topic.title.replace(/\|/g, '\\|') + '](' + target + '/lesson.md)';
}

function phaseTopics(phase) {
  return topics.filter((topic) => topic.phaseId === phase.id);
}

// ------------------------------------------------------------------ README inventory

function buildInventory() {
  const lines = [];
  const practice = manifest.phases.filter((phase) => phase.type === 'practice');
  const total = topics.length;
  const writtenCount = topics.filter(isWritten).length;
  lines.push('**Planned: ' + total + ' practice topics, ' + total * manifest.problemsPerTopic + ' practice problems (' + manifest.problemsPerTopic + ' per topic), each with a full solution. Written so far: ' + writtenCount + ' topics, ' + writtenCount * manifest.problemsPerTopic + ' problems.** See [docs/BUILD-STATUS.md](docs/BUILD-STATUS.md).');
  lines.push('');
  const phaseZero = manifest.phases[0];
  lines.push('### Phase 0: ' + phaseZero.title + ' (orientation, no problem set)');
  lines.push('');
  for (const name of phaseZero.files.filter((file) => file.endsWith('.md') && file !== 'README.md')) {
    const title = name.replace(/^\d+-/, '').replace(/\.md$/, '').replace(/-/g, ' ');
    lines.push('- [' + title.charAt(0).toUpperCase() + title.slice(1) + '](' + phaseZero.dir + '/' + name + ')');
  }
  lines.push('');
  for (const phase of practice) {
    const members = phaseTopics(phase);
    lines.push('### Phase ' + phase.id + ': ' + phase.title + ' (' + members.length + ' topics, ' + members.length * manifest.problemsPerTopic + ' problems)');
    lines.push('');
    lines.push('| # | Topic | Level | Lesson | Problems |');
    lines.push('|---|---|---|---|---|');
    for (const topic of members) {
      const written = isWritten(topic);
      lines.push('| ' + String(topic.number).padStart(2, '0') + ' | ' + topic.title.replace(/\|/g, '\\|') + ' | ' + topic.level + ' | ' + (written ? '[lesson](' + topic.dir + '/lesson.md)' : 'planned') + ' | ' + (written ? '[50 problems](' + topic.dir + '/problems.md)' : 'planned') + ' |');
    }
    lines.push('');
  }
  return lines.join('\n');
}

// ------------------------------------------------------------------ roadmap table

function buildRoadmapTable() {
  const lines = ['| Order | Phase | Topic | Level | Needs first | Est. hours |', '|---|---|---|---|---|---|'];
  for (const topic of topics) {
    const needs = (topic.prerequisites || []).map((key) => '`' + key + '`').join(', ') || 'Phase 0';
    lines.push('| ' + String(topic.globalIndex + 1).padStart(2, '0') + ' | ' + topic.phaseId + ' | ' + topicTitleLink(topic) + ' | ' + topic.level + ' | ' + needs + ' | ' + topic.hours + ' |');
  }
  return lines.join('\n');
}

// ------------------------------------------------------------------ phase README tables

function buildPhaseTable(phase) {
  const lines = ['| # | Topic | Level | Est. hours | Needs first | Lesson | Problems |', '|---|---|---|---|---|---|---|'];
  for (const topic of phaseTopics(phase)) {
    const needs = (topic.prerequisites || []).map((key) => '`' + key + '`').join(', ');
    const written = isWritten(topic);
    const base = './' + path.posix.basename(topic.dir);
    lines.push('| ' + String(topic.number).padStart(2, '0') + ' | ' + topic.title.replace(/\|/g, '\\|') + ' | ' + topic.level + ' | ' + topic.hours + ' | ' + needs + ' | ' + (written ? '[lesson](' + base + '/lesson.md)' : 'planned') + ' | ' + (written ? '[50 problems](' + base + '/problems.md)' : 'planned') + ' |');
  }
  const hours = phaseTopics(phase).reduce((sum, topic) => sum + topic.hours, 0);
  lines.push('');
  lines.push('Estimated study time for this phase: about **' + hours + ' hours** (lessons plus all ' + phaseTopics(phase).length * manifest.problemsPerTopic + ' problems), plus about ' + CHECKPOINT_HOURS + ' hours for the checkpoint.');
  return lines.join('\n');
}

// ------------------------------------------------------------------ build status

function phaseCounts() {
  return manifest.phases.filter((phase) => phase.type === 'practice').map((phase) => {
    const members = phaseTopics(phase);
    const written = members.filter(isWritten);
    return { phase, members, written, pending: members.filter((topic) => !written.includes(topic)) };
  });
}

function buildStatusTable(withRemaining) {
  const rows = withRemaining
    ? ['| Phase | Written | Problems written | Not written yet |', '|---|---|---|---|']
    : ['| Phase | Topics written | Status |', '|---|---|---|'];
  for (const entry of phaseCounts()) {
    const label = 'Phase ' + entry.phase.id + ': ' + entry.phase.title;
    const counts = entry.written.length + ' of ' + entry.members.length;
    const state = entry.pending.length === 0 ? 'complete' : entry.written.length === 0 ? 'not started' : 'in progress';
    if (withRemaining) {
      rows.push('| ' + label + ' | ' + counts + ' | ' + entry.written.length * manifest.problemsPerTopic + ' | ' + (entry.pending.map((topic) => '`' + topic.key + '`').join(', ') || 'none') + ' |');
    } else {
      rows.push('| ' + label + ' | ' + counts + ' | ' + state + ' |');
    }
  }
  return rows.join('\n');
}

function buildStatusBanner() {
  const written = topics.filter(isWritten).length;
  const lines = [];
  lines.push('> **Status: this course is partly written.** ' + written + ' of ' + topics.length + ' practice topics are finished and validated (' + written * manifest.problemsPerTopic + ' of ' + topics.length * manifest.problemsPerTopic + ' planned problems), plus Phase 0, the three cheatsheets and the study documents. The rest are planned and listed below as "planned". Details and how to continue: [docs/BUILD-STATUS.md](docs/BUILD-STATUS.md).');
  lines.push('>');
  lines.push('> ' + buildStatusTable(false).split('\n').join('\n> '));
  return lines.join('\n');
}

// ------------------------------------------------------------------ study plan

function weeksFor(hours, hoursPerDay) {
  return Math.ceil(hours / (WEEKLY_STUDY_DAYS * hoursPerDay));
}

function buildTimeEstimates() {
  const lessonsAndProblems = topics.reduce((sum, topic) => sum + topic.hours, 0);
  const checkpoints = (manifest.phases.length - 1) * CHECKPOINT_HOURS;
  const everything = PHASE_ZERO_HOURS + lessonsAndProblems + checkpoints;
  const passOne = PHASE_ZERO_HOURS + lessonsAndProblems * PASS_ONE_SHARE + checkpoints;
  const rows = ['| Study time per day | Pass 1 only (problems 01-30 of every topic) | Everything (all 50 problems of every topic) |', '|---|---|---|'];
  for (const hoursPerDay of [1, 1.5, 2]) {
    const one = weeksFor(passOne, hoursPerDay);
    const all = weeksFor(everything, hoursPerDay);
    rows.push('| ' + hoursPerDay + ' hour' + (hoursPerDay === 1 ? '' : 's') + ' | about ' + one + ' weeks (' + (one / 4.345).toFixed(0) + ' months) | about ' + all + ' weeks (' + (all / 4.345).toFixed(0) + ' months) |');
  }
  rows.push('');
  rows.push('These numbers assume five study days a week and do **not** include catch-up weeks. They are estimates of effort (about ' + Math.round(passOne) + ' hours for Pass 1 and ' + Math.round(everything) + ' hours for everything), not promises about how skilled you will be at the end.');
  return rows.join('\n');
}

function buildSchedule() {
  const blocks = [{ phase: 0, label: 'Phase 0: Getting started', hours: PHASE_ZERO_HOURS }];
  for (const phase of manifest.phases.filter((entry) => entry.type === 'practice')) {
    const members = phaseTopics(phase);
    for (let start = 0; start < members.length; start += GROUP_SIZE) {
      const group = members.slice(start, start + GROUP_SIZE);
      for (const topic of group) {
        blocks.push({ phase: phase.id, label: '`' + topic.key + '`, Pass 1 (problems 01-30)', hours: topic.hours * PASS_ONE_SHARE });
      }
      for (const topic of group) {
        blocks.push({ phase: phase.id, label: '`' + topic.key + '`, Pass 2 (problems 31-50)', hours: topic.hours * (1 - PASS_ONE_SHARE) });
      }
    }
    blocks.push({ phase: phase.id, label: 'Phase ' + phase.id + ' checkpoint and review', hours: CHECKPOINT_HOURS });
  }

  const weeks = [];
  let week = { number: 1, items: [], hours: 0, phases: new Set() };
  const startNewWeek = () => {
    weeks.push(week);
    week = { number: week.number + 1, items: [], hours: 0, phases: new Set() };
  };
  const isCatchUpWeek = (number) => number % 6 === 0;
  for (const block of blocks) {
    let remaining = block.hours;
    let first = true;
    while (remaining > 0.001) {
      if (isCatchUpWeek(week.number)) {
        week.catchUp = true;
        startNewWeek();
      }
      const room = WEEK_CAPACITY - week.hours;
      if (room < 0.001) {
        startNewWeek();
        continue;
      }
      const used = Math.min(room, remaining);
      week.items.push(block.label + (first ? '' : ' (continued)'));
      week.hours += used;
      week.phases.add(block.phase);
      remaining -= used;
      first = false;
    }
  }
  if (week.items.length > 0 || week.catchUp) {
    weeks.push(week);
  }

  const lines = [];
  for (const phase of manifest.phases) {
    const members = weeks.filter((entry) => entry.phases.has(phase.id) && !entry.catchUp);
    if (members.length === 0) continue;
    const first = members[0].number;
    const last = members[members.length - 1].number;
    lines.push('<details>');
    lines.push('<summary><strong>Phase ' + phase.id + ': ' + phase.title + '</strong> (weeks ' + first + '-' + last + ')</summary>');
    lines.push('');
    lines.push('| Week | What to do (about ' + WEEK_CAPACITY + ' hours: 1.5 hours a day, Monday to Friday) |');
    lines.push('|---|---|');
    for (const entry of weeks) {
      if (entry.number < first || entry.number > last) continue;
      if (!entry.catchUp && !entry.phases.has(phase.id)) continue;
      if (entry.catchUp) {
        lines.push('| ' + entry.number + ' | **Catch-up and revision week.** No new topics: redo problems you skipped or needed hints for, re-read the "Common mistakes" of recent lessons, and rest. |');
      } else {
        lines.push('| ' + entry.number + ' | ' + entry.items.join('; ') + ' |');
      }
    }
    lines.push('');
    lines.push('</details>');
    lines.push('');
  }
  lines.push('Total: **' + weeks.length + ' weeks** at 1.5 hours a day, including a catch-up week after every five study weeks.');
  return lines.join('\n');
}

// ------------------------------------------------------------------ progress tracker

function buildTracker() {
  const lines = [];
  lines.push('# Progress Tracker');
  lines.push('');
  lines.push('Change `[ ]` to `[x]` as you go. Edit this file freely: it is yours, and the documentation builder never overwrites it unless you pass `--force-tracker`.');
  lines.push('');
  lines.push('**How to read the columns**');
  lines.push('');
  lines.push('- **Lesson**: you read the lesson and ran its `examples.js`.');
  lines.push('- **Guided**: you did the guided exercises (section H of the lesson).');
  lines.push('- **01-10 ... 41-50**: you attempted those problems before reading any solution. Tick a column when every problem in it is solved, or you read the solution and then re-solved it from scratch a day later.');
  lines.push('- **Checklist**: every item in the lesson\'s mastery checklist (section J) is true.');
  lines.push('- **Revised**: you came back one week later, re-solved three problems without hints, and they went well.');
  lines.push('');
  lines.push('Pass 1 means problems 01-30 in every topic of a group; Pass 2 means problems 31-50. See [STUDY-PLAN.md](STUDY-PLAN.md).');
  lines.push('');
  lines.push('| Date started | Date finished | Notes |');
  lines.push('|---|---|---|');
  lines.push('| | | |');
  lines.push('');
  lines.push('## Phase 0: Getting Started');
  lines.push('');
  lines.push('- [ ] [What is programming?](00-getting-started/01-what-is-programming.md)');
  lines.push('- [ ] [Setup and first program](00-getting-started/02-setup-and-first-program.md) (Node.js installed, `hello.js` runs)');
  lines.push('- [ ] [Debugging and problem-solving habits](00-getting-started/03-debugging-and-problem-solving-habits.md)');
  lines.push('- [ ] [Phase 0 checkpoint](assessments/phase-0-checkpoint.md)');
  lines.push('');
  for (const phase of manifest.phases.filter((entry) => entry.type === 'practice')) {
    lines.push('## Phase ' + phase.id + ': ' + phase.title);
    lines.push('');
    lines.push('| # | Topic | Lesson | Guided | 01-10 | 11-20 | 21-30 | 31-40 | 41-50 | Checklist | Revised |');
    lines.push('|---|---|---|---|---|---|---|---|---|---|---|');
    for (const topic of phaseTopics(phase)) {
      lines.push('| ' + String(topic.number).padStart(2, '0') + ' | ' + topicTitleLink(topic) + ' | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] | [ ] |');
    }
    lines.push('');
    lines.push('- [ ] [Phase ' + phase.id + ' checkpoint](assessments/phase-' + phase.id + '-checkpoint.md) passed (do not start the next phase before this)');
    lines.push('');
  }
  lines.push('## Final milestones');
  lines.push('');
  lines.push('- [ ] [Mixed practice](assessments/mixed-practice.md) completed');
  lines.push('- [ ] Re-solved 10 problems from Phase 7 and 10 from Phase 8 without hints, out loud, in a time limit');
  lines.push('');
  return lines.join('\n');
}

// ------------------------------------------------------------------ run

const results = [];
results.push(['README.md status', replaceBlock('README.md', 'status', buildStatusBanner())]);
results.push(['README.md inventory', replaceBlock('README.md', 'inventory', buildInventory())]);
results.push(['docs/BUILD-STATUS.md phase table', replaceBlock('docs/BUILD-STATUS.md', 'phase-status', buildStatusTable(true))]);
results.push(['LEARNING-ROADMAP.md table', replaceBlock('LEARNING-ROADMAP.md', 'roadmap-table', buildRoadmapTable())]);
results.push(['STUDY-PLAN.md estimates', replaceBlock('STUDY-PLAN.md', 'time-estimates', buildTimeEstimates())]);
results.push(['STUDY-PLAN.md schedule', replaceBlock('STUDY-PLAN.md', 'schedule', buildSchedule())]);
for (const phase of manifest.phases.filter((entry) => entry.type === 'practice')) {
  results.push([phase.dir + '/README.md table', replaceBlock(phase.dir + '/README.md', 'topics', buildPhaseTable(phase))]);
}

const trackerFile = path.join(root, 'PROGRESS-TRACKER.md');
if (forceTracker || !fs.existsSync(trackerFile)) {
  fs.writeFileSync(trackerFile, buildTracker());
  results.push(['PROGRESS-TRACKER.md', true]);
} else {
  results.push(['PROGRESS-TRACKER.md (kept your ticks; use --force-tracker to rebuild)', true]);
}

for (const [name, ok] of results) {
  console.log((ok ? 'updated  ' : 'skipped  ') + name + (ok ? '' : ' (file or markers not present yet)'));
}
