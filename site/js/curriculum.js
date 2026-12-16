// Builds the navigation model from curriculum.json (same folder rules as scripts/lib/curriculum.js:
// a topic lives in "<phase dir>/<NN>-<key>/" with lesson.md, examples.js and problems.md).

const pad = (n) => String(n).padStart(2, '0');

function titleFromFile(file) {
  const base = file.replace(/\.(md|js|py)$/, '').replace(/^\d+[-_]/, '').replace(/[-_]/g, ' ');
  return base.charAt(0).toUpperCase() + base.slice(1);
}

// Guides and cheat sheets are listed per language: the sidebar and the home page show only the ones for the
// language the learner picked. GUIDES and CHEATSHEETS hold both, for search and for the page-title lookup.
export const JS_GUIDES = [
  { path: 'START-HERE.md', title: 'Start here' },
  { path: 'STUDY-PLAN.md', title: 'Study plan' },
  { path: 'LEARNING-ROADMAP.md', title: 'Learning roadmap' },
  { path: 'README.md', title: 'Course overview' },
  { path: 'javascript/README.md', title: 'Real-world JavaScript' },
];
export const PY_GUIDES = [
  { path: 'python/STUDY-PLAN.md', title: 'Python study plan' },
  { path: 'python/README.md', title: 'Python overview' },
];
export const GUIDES = JS_GUIDES.concat(PY_GUIDES);

export const JS_CHEATSHEETS = [
  { path: 'cheatsheets/javascript-reference.md', title: 'JavaScript reference' },
  { path: 'cheatsheets/dsa-patterns.md', title: 'DSA patterns' },
  { path: 'cheatsheets/complexity-reference.md', title: 'Complexity reference' },
];
export const PY_CHEATSHEETS = [{ path: 'cheatsheets/python-reference.md', title: 'Python reference' }];
export const CHEATSHEETS = JS_CHEATSHEETS.concat(PY_CHEATSHEETS);

export async function loadModel() {
  const res = await fetch('curriculum.json');
  if (!res.ok) throw new Error('curriculum.json could not be loaded (' + res.status + ')');
  const manifest = await res.json();

  const phases = [];
  const topics = [];
  const pages = new Map(); // path -> { title, topic?, phase?, kind }
  const sequence = []; // ordered "units" used for previous / next and overall progress

  for (const p of manifest.phases) {
    const phase = {
      id: p.id,
      dir: p.dir,
      title: p.title,
      why: p.why || '',
      type: p.type,
      readme: p.dir + '/README.md',
      items: [], // sidebar entries
      units: [], // progress units
    };
    pages.set(phase.readme, { title: 'Phase ' + p.id + ' overview', phase, kind: 'phase' });

    if (p.topics && p.topics.length) {
      p.topics.forEach((t, i) => {
        const dir = p.dir + '/' + pad(i + 1) + '-' + t.key;
        const topic = Object.assign({}, t, {
          phase,
          number: i + 1,
          label: p.id + '.' + pad(i + 1),
          dir,
          id: dir,
          lesson: dir + '/lesson.md',
          examples: dir + '/examples.js',
          problems: dir + '/problems.md',
          kind: 'topic',
        });
        topics.push(topic);
        phase.items.push(topic);
        phase.units.push(topic);
        sequence.push(topic);
        pages.set(topic.lesson, { title: t.title, topic, kind: 'lesson' });
        pages.set(topic.examples, { title: t.title + ': examples', topic, kind: 'examples' });
        pages.set(topic.problems, { title: t.title + ': practice problems', topic, kind: 'problems' });
      });
    } else {
      // Orientation phase: a handful of plain files listed in curriculum.json.
      const files = p.files || [];
      for (const f of files) {
        if (f === 'README.md') continue;
        const path = p.dir + '/' + f;
        const isMd = f.endsWith('.md');
        const item = {
          kind: isMd ? 'guide' : 'code',
          id: path,
          path,
          title: titleFromFile(f),
          phase,
          label: isMd ? f.slice(0, 2) : '</>',
        };
        phase.items.push(item);
        if (isMd) {
          phase.units.push(item);
          sequence.push(item);
        }
        pages.set(path, { title: item.title, item, phase, kind: item.kind });
      }
    }
    phases.push(phase);
  }

  // Tracks (a separate list in curriculum.json: they have no problem sets or checkpoints). A track belongs to
  // Python ("lang": "py", the default) or to JavaScript ("lang": "js"). Each item is a lesson file in "<track dir>/";
  // run is 'browser' (the in-page runner) or 'local' (needs a terminal), and only matters for .py and .js files.
  const tracks = [];
  const pyUnits = [];
  const jsTrackUnits = [];
  const solutionsByTopic = new Map(); // topic folder -> the Python solutions item for it
  for (const t of manifest.tracks || []) {
    const lang = t.lang === 'js' ? 'js' : 'py';
    const track = { id: t.id, dir: t.dir, title: t.title, why: t.why || '', lang, readme: t.dir + '/README.md', items: [], units: [] };
    pages.set(track.readme, { title: t.title + ': overview', track, kind: 'track' });
    for (const raw of t.items || []) {
      const file = typeof raw === 'string' ? raw : raw.file;
      const path = t.dir + '/' + file;
      const isCode = file.endsWith('.py') || file.endsWith('.js');
      const item = {
        kind: 'tracklesson',
        id: path,
        path,
        title: (raw && raw.title) || titleFromFile(file),
        track,
        label: pad(track.items.length + 1),
        run: isCode ? (raw && raw.run === 'local' ? 'local' : 'browser') : null,
        why: (raw && raw.why) || '',
        forTopic: (raw && raw.for) || '', // a solutions file names the course topic whose problems it answers
      };
      if (item.forTopic) solutionsByTopic.set(item.forTopic, item);
      track.items.push(item);
      track.units.push(item);
      (lang === 'js' ? jsTrackUnits : pyUnits).push(item);
      pages.set(path, { title: item.title, item, track, kind: isCode ? 'trackcode' : 'trackguide' });
    }
    tracks.push(track);
  }

  const assessments = [{ path: 'assessments/phase-assessments.md', title: 'Assessments overview' }];
  for (const phase of phases) {
    assessments.push({ path: 'assessments/phase-' + phase.id + '-checkpoint.md', title: 'Phase ' + phase.id + ' checkpoint' });
  }
  assessments.push({ path: 'assessments/mixed-practice.md', title: 'Mixed practice (final)' });
  for (const g of GUIDES.concat(CHEATSHEETS, assessments)) pages.set(g.path, { title: g.title, kind: 'doc' });

  // Prefix sequence with the Phase 0 README so "next" from the roadmap flows in.
  const units = phases.flatMap((p) => p.units);

  // What each language counts as its course: JavaScript is the topics and guides plus its tracks; Python is its tracks.
  const unitsByLang = { js: units.concat(jsTrackUnits), py: pyUnits };
  const trackUnits = pyUnits.concat(jsTrackUnits);
  return { manifest, phases, topics, pages, sequence, units, assessments, tracks, pyUnits, jsTrackUnits, trackUnits, unitsByLang, solutionsByTopic };
}

// Which sequence entry (topic or guide) a path belongs to, if any.
export function unitForPath(model, path) {
  const meta = model.pages.get(path);
  if (!meta) return null;
  if (meta.topic) return meta.topic;
  if (meta.item && (meta.item.kind === 'guide' || meta.item.kind === 'tracklesson')) return meta.item;
  return null;
}

export function prevNext(model, unit) {
  const seq = unit.track ? (unit.track.lang === 'js' ? model.jsTrackUnits : model.pyUnits) : model.sequence; // each language's track lessons have their own order
  const i = seq.indexOf(unit);
  if (i < 0) return {};
  return { prev: seq[i - 1], next: seq[i + 1] };
}

export function unitPath(unit) {
  return unit.kind === 'topic' ? unit.lesson : unit.path;
}
