'use strict';

// Small, dependency-free Markdown helpers used by the validator and the doc builder.
// They understand only what this project needs: fenced code blocks, headings and links.

const FENCE_OPEN = /^(\s*)(`{3,}|~{3,})\s*([^\s`]*)\s*(.*)$/;

function splitLines(text) {
  return text.replace(/\r\n/g, '\n').split('\n');
}

// Returns every fenced code block with 1-based line numbers.
// A closing fence must use the same character and be at least as long as the opening fence,
// so a ```` block can safely contain ``` lines.
function parseFences(text) {
  const lines = splitLines(text);
  const fences = [];
  let index = 0;
  while (index < lines.length) {
    const match = FENCE_OPEN.exec(lines[index]);
    if (!match) {
      index += 1;
      continue;
    }
    const indent = match[1];
    const marker = match[2];
    const lang = match[3].toLowerCase();
    const closing = new RegExp('^\\s*' + marker[0] + '{' + marker.length + ',}\\s*$');
    let end = index + 1;
    while (end < lines.length && !closing.test(lines[end])) {
      end += 1;
    }
    const closed = end < lines.length;
    const body = lines.slice(index + 1, end).map((line) => {
      return line.startsWith(indent) ? line.slice(indent.length) : line.trimStart();
    });
    fences.push({
      lang,
      info: match[4],
      code: body.join('\n'),
      startLine: index + 1,
      endLine: (closed ? end : lines.length - 1) + 1,
      closed,
    });
    index = end + 1;
  }
  return fences;
}

function fencedLineSet(text) {
  const set = new Set();
  for (const fence of parseFences(text)) {
    for (let line = fence.startLine; line <= fence.endLine; line += 1) {
      set.add(line);
    }
  }
  return set;
}

function plainHeadingText(raw) {
  return raw
    .replace(/\[([^\]]*)\]\([^)]*\)/g, '$1')
    .replace(/[`*]/g, '')
    .trim();
}

// GitHub-style heading slug (close enough for in-repo anchor checks).
function slugify(raw) {
  return plainHeadingText(raw)
    .toLowerCase()
    .replace(/[^\p{L}\p{N}\p{M}\s_-]/gu, '')
    .replace(/\s/g, '-');
}

// Headings outside code fences, with unique GitHub-style slugs.
function parseHeadings(text) {
  const lines = splitLines(text);
  const inFence = fencedLineSet(text);
  const seen = new Map();
  const headings = [];
  lines.forEach((line, index) => {
    const lineNumber = index + 1;
    if (inFence.has(lineNumber)) {
      return;
    }
    const match = /^(#{1,6})\s+(.+?)\s*#*\s*$/.exec(line);
    if (!match) {
      return;
    }
    const base = slugify(match[2]);
    const count = seen.get(base) || 0;
    seen.set(base, count + 1);
    headings.push({
      level: match[1].length,
      text: plainHeadingText(match[2]),
      raw: match[2],
      line: lineNumber,
      slug: count === 0 ? base : base + '-' + count,
    });
  });
  return headings;
}

// The line range [start, end] (1-based, inclusive) owned by headings[index]:
// from the heading up to the line before the next heading of the same or higher level.
function sectionRange(headings, index, totalLines, maxLevel) {
  const heading = headings[index];
  const stopLevel = maxLevel === undefined ? heading.level : Math.min(heading.level, maxLevel);
  let end = totalLines;
  for (let next = index + 1; next < headings.length; next += 1) {
    if (headings[next].level <= stopLevel) {
      end = headings[next].line - 1;
      break;
    }
  }
  return { start: heading.line, end };
}

// Markdown links and images outside code fences and inline code.
function extractLinks(text) {
  const lines = splitLines(text);
  const inFence = fencedLineSet(text);
  const links = [];
  lines.forEach((line, index) => {
    if (inFence.has(index + 1)) {
      return;
    }
    const withoutInlineCode = line.replace(/`[^`]*`/g, (span) => ' '.repeat(span.length));
    const pattern = /!?\[([^\]]*)\]\(([^)\s]+)(?:\s+"[^"]*")?\)/g;
    let match = pattern.exec(withoutInlineCode);
    while (match) {
      links.push({ text: match[1], target: match[2], line: index + 1 });
      match = pattern.exec(withoutInlineCode);
    }
  });
  return links;
}

// Prose with code fences removed, for word counts and phrase scans.
function proseOnly(text) {
  const lines = splitLines(text);
  const inFence = fencedLineSet(text);
  return lines.filter((_, index) => !inFence.has(index + 1)).join('\n');
}

function countWords(text) {
  const words = text.match(/[\p{L}\p{N}'’-]+/gu);
  return words ? words.length : 0;
}

module.exports = {
  splitLines,
  parseFences,
  fencedLineSet,
  parseHeadings,
  sectionRange,
  extractLinks,
  proseOnly,
  countWords,
  slugify,
};
