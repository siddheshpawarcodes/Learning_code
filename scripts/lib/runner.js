'use strict';

// Safe-ish execution of the JavaScript that lives inside the lessons and solutions.
//
// Safety measures (this code is written by us, but we still treat it with care):
//   1. A static scan refuses blocks that use network, process-spawning, file-writing,
//      eval-like or browser APIs.
//   2. Every block runs in its own child process, in its own empty temporary directory.
//   3. Standard input is closed, output is capped, and a timeout kills runaway programs.

const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const vm = require('node:vm');
const { spawn } = require('node:child_process');

const BLOCKED_MODULES = 'child_process|net|http|https|http2|dgram|dns|tls|cluster|worker_threads|vm|inspector|repl';

const UNSAFE_PATTERNS = [
  {
    pattern: new RegExp('require\\(\\s*[\'"](?:node:)?(?:' + BLOCKED_MODULES + ')[\'"]\\s*\\)'),
    reason: 'requires a blocked module (network, process-spawning or vm)',
  },
  {
    pattern: new RegExp('\\bfrom\\s+[\'"](?:node:)?(?:' + BLOCKED_MODULES + ')[\'"]'),
    reason: 'imports a blocked module (network, process-spawning or vm)',
  },
  { pattern: /\bfetch\s*\(/, reason: 'uses fetch (network)' },
  { pattern: /\bXMLHttpRequest\b|\bWebSocket\b/, reason: 'uses a browser network API' },
  { pattern: /\beval\s*\(/, reason: 'uses eval' },
  { pattern: /\bnew\s+Function\s*\(/, reason: 'uses the Function constructor' },
  {
    pattern: /\b(?:writeFile|writeFileSync|appendFile|appendFileSync|unlinkSync|rmSync|rmdirSync|mkdirSync|renameSync|copyFileSync|createWriteStream|chmodSync|truncateSync|symlinkSync)\s*\(/,
    reason: 'writes to or deletes files',
  },
  { pattern: /\bfs(?:\.promises)?\.(?:writeFile|appendFile|unlink|rm|rmdir|mkdir|rename|copyFile|chmod|truncate|symlink)\b/, reason: 'writes to or deletes files' },
  { pattern: /\bprocess\.(?:kill|chdir|abort|binding|dlopen)\b/, reason: 'uses a blocked process API' },
  { pattern: /\bdocument\.(?:getElementById|querySelector|createElement|body)\b|\bwindow\.(?:location|document|localStorage|alert|prompt)\b|\balert\s*\(|\bprompt\s*\(|\blocalStorage\b/, reason: 'uses a browser-only API' },
];

// Returns a list of reasons the code must not be executed (empty when it is fine).
function scanUnsafe(code) {
  const reasons = [];
  for (const rule of UNSAFE_PATTERNS) {
    if (rule.pattern.test(code) && !reasons.includes(rule.reason)) {
      reasons.push(rule.reason);
    }
  }
  return reasons;
}

// Compiles the code the way Node wraps a CommonJS file, without running it.
// Returns null when the syntax is valid, otherwise a short message.
function checkSyntax(code, filename) {
  try {
    new vm.Script('(function (exports, require, module, __filename, __dirname) {' + code + '\n})', {
      filename: filename || 'snippet.js',
    });
    return null;
  } catch (error) {
    return error.name + ': ' + error.message;
  }
}

function runProgram(code, options) {
  const timeoutMs = (options && options.timeoutMs) || 10000;
  const outputLimit = 1000000;
  return new Promise((resolve) => {
    const directory = fs.mkdtempSync(path.join(os.tmpdir(), 'jsdsa-run-'));
    const file = path.join(directory, 'program.js');
    fs.writeFileSync(file, code);
    const env = Object.assign({}, process.env, { NODE_NO_WARNINGS: '1' });
    if (process.versions.electron) {
      env.ELECTRON_RUN_AS_NODE = '1';
    }
    const started = Date.now();
    let stdout = '';
    let stderr = '';
    let timedOut = false;
    let finished = false;

    const finish = (result) => {
      if (finished) {
        return;
      }
      finished = true;
      fs.rmSync(directory, { recursive: true, force: true });
      resolve(Object.assign({ stdout, stderr, timedOut, ms: Date.now() - started }, result));
    };

    const child = spawn(process.execPath, [file], {
      cwd: directory,
      env,
      stdio: ['ignore', 'pipe', 'pipe'],
    });
    const timer = setTimeout(() => {
      timedOut = true;
      child.kill('SIGKILL');
    }, timeoutMs);

    child.stdout.on('data', (chunk) => {
      if (stdout.length < outputLimit) {
        stdout += chunk;
      }
    });
    child.stderr.on('data', (chunk) => {
      if (stderr.length < outputLimit) {
        stderr += chunk;
      }
    });
    child.on('error', (error) => {
      clearTimeout(timer);
      finish({ exitCode: -1, signal: null, stderr: stderr + String(error) });
    });
    child.on('close', (exitCode, signal) => {
      clearTimeout(timer);
      finish({ exitCode, signal });
    });
  });
}

// Runs async task functions with a fixed number in flight at once.
async function runPool(tasks, concurrency) {
  const results = new Array(tasks.length);
  let next = 0;
  async function worker() {
    while (next < tasks.length) {
      const index = next;
      next += 1;
      results[index] = await tasks[index]();
    }
  }
  const workers = [];
  for (let i = 0; i < Math.max(1, Math.min(concurrency, tasks.length)); i += 1) {
    workers.push(worker());
  }
  await Promise.all(workers);
  return results;
}

// Output comparison ignores trailing whitespace and a trailing blank line.
function normalizeOutput(text) {
  return text
    .replace(/\r\n/g, '\n')
    .split('\n')
    .map((line) => line.replace(/\s+$/, ''))
    .join('\n')
    .replace(/\n+$/, '');
}

module.exports = { scanUnsafe, checkSyntax, runProgram, runPool, normalizeOutput };
