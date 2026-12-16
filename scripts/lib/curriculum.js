'use strict';

const fs = require('node:fs');
const path = require('node:path');

// Loads curriculum.json and flattens it into an ordered list of practice topics.
// A topic's folder is "<phase dir>/<NN>-<key>", where NN is its position inside the phase.
function loadCurriculum(root) {
  const manifest = JSON.parse(fs.readFileSync(path.join(root, 'curriculum.json'), 'utf8'));
  const topics = [];
  for (const phase of manifest.phases) {
    phase.topics.forEach((topic, index) => {
      const number = String(index + 1).padStart(2, '0');
      topics.push(
        Object.assign({}, topic, {
          phaseId: phase.id,
          phaseTitle: phase.title,
          number: index + 1,
          countInPhase: phase.topics.length,
          dir: phase.dir + '/' + number + '-' + topic.key,
          globalIndex: topics.length,
        })
      );
    });
  }
  return { manifest, topics };
}

// Problems on the manifest itself: duplicate keys, unknown or out-of-order prerequisites, bad fields.
function checkManifest(manifest, topics) {
  const problems = [];
  const byKey = new Map();
  for (const topic of topics) {
    if (byKey.has(topic.key)) {
      problems.push('duplicate topic key "' + topic.key + '"');
    }
    byKey.set(topic.key, topic);
  }
  for (const topic of topics) {
    if (!/^[a-z0-9]+(-[a-z0-9]+)*$/.test(topic.key)) {
      problems.push('topic key "' + topic.key + '" must be lowercase-hyphenated');
    }
    if (!topic.title || !topic.scope) {
      problems.push('topic "' + topic.key + '" needs a title and a scope');
    }
    if (!Number.isInteger(topic.level) || topic.level < 0 || topic.level > 4) {
      problems.push('topic "' + topic.key + '" needs a level from 0 to 4');
    }
    if (!(topic.hours > 0)) {
      problems.push('topic "' + topic.key + '" needs positive hours');
    }
    for (const prerequisite of topic.prerequisites || []) {
      const found = byKey.get(prerequisite);
      if (!found) {
        problems.push('topic "' + topic.key + '" lists unknown prerequisite "' + prerequisite + '"');
      } else if (found.globalIndex >= topic.globalIndex) {
        problems.push('topic "' + topic.key + '" has prerequisite "' + prerequisite + '" that does not come earlier');
      }
    }
    if (topic.globalIndex > 0 && (topic.prerequisites || []).length === 0) {
      problems.push('topic "' + topic.key + '" must list at least one prerequisite');
    }
  }
  const phaseIds = manifest.phases.map((phase) => phase.id);
  phaseIds.forEach((id, index) => {
    if (id !== index) {
      problems.push('phase ids must be 0,1,2,... in order (found ' + id + ' at position ' + index + ')');
    }
  });
  problems.push(...checkTracks(manifest));
  return problems;
}

// Tracks (the optional "tracks" list; "lang" is "py" by default or "js"): unique ids, a folder and title each, and well-formed items.
// A lesson that cannot run in the browser must say why; the site shows that reason to the learner.
function checkTracks(manifest) {
  const problems = [];
  const ids = new Set();
  for (const track of manifest.tracks || []) {
    const label = 'track "' + (track.id || '?') + '"';
    if (!track.id || ids.has(track.id)) problems.push(label + ' needs a unique id');
    ids.add(track.id);
    if (!track.dir || !track.title) problems.push(label + ' needs a dir and a title');
    const lang = track.lang === undefined ? 'py' : track.lang;
    if (lang !== 'py' && lang !== 'js') problems.push(label + ' has lang "' + lang + '" (use "py" or "js")');
    const codeExt = lang === 'js' ? 'js' : 'py';
    if (!Array.isArray(track.items) || track.items.length === 0) problems.push(label + ' needs at least one item');
    const files = new Set();
    for (const item of track.items || []) {
      const file = typeof item === 'string' ? item : item && item.file;
      if (!file || !new RegExp('\\.(' + codeExt + '|md)$').test(file)) {
        problems.push(label + ' has an item that is not a .' + codeExt + ' or .md file: ' + JSON.stringify(item));
        continue;
      }
      if (files.has(file)) problems.push(label + ' lists "' + file + '" twice');
      files.add(file);
      const run = typeof item === 'string' ? undefined : item.run;
      if (run !== undefined && run !== 'browser' && run !== 'local') problems.push(label + ' item "' + file + '" has run "' + run + '" (use "browser" or "local")');
      if (typeof item === 'object' && item.for !== undefined && typeof item.for !== 'string') problems.push(label + ' item "' + file + '" has a "for" that is not a topic folder name');
      if (run === 'local' && !item.why) problems.push(label + ' item "' + file + '" runs locally, so it needs a "why" the site can show');
    }
  }
  return problems;
}

module.exports = { loadCurriculum, checkManifest, checkTracks };
