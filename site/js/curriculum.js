// Builds the navigation model from curriculum.json (same folder rules as scripts/lib/curriculum.js:
// a topic lives in "<phase dir>/<NN>-<key>/" with lesson.md, examples.js and problems.md).

const pad = (n) => String(n).padStart(2, '0');

function titleFromFile(file) {
  const base = file.replace(/\.(md|js)$/, '').replace(/^\d+-/, '').replace(/-/g, ' ');
  return base.charAt(0).toUpperCase() + base.slice(1);
}

export const GUIDES = [
  { path: 'START-HERE.md', title: 'Start here' },
  { path: 'STUDY-PLAN.md', title: 'Study plan' },
  { path: 'LEARNING-ROADMAP.md', title: 'Learning roadmap' },
  { path: 'README.md', title: 'Course overview' },
];

export const CHEATSHEETS = [
  { path: 'cheatsheets/javascript-reference.md', title: 'JavaScript reference' },
  { path: 'cheatsheets/dsa-patterns.md', title: 'DSA patterns' },
  { path: 'cheatsheets/complexity-reference.md', title: 'Complexity reference' },
];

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

  const assessments = [{ path: 'assessments/phase-assessments.md', title: 'Assessments overview' }];
  for (const phase of phases) {
    assessments.push({ path: 'assessments/phase-' + phase.id + '-checkpoint.md', title: 'Phase ' + phase.id + ' checkpoint' });
  }
  assessments.push({ path: 'assessments/mixed-practice.md', title: 'Mixed practice (final)' });
  for (const g of GUIDES.concat(CHEATSHEETS, assessments)) pages.set(g.path, { title: g.title, kind: 'doc' });

  // Prefix sequence with the Phase 0 README so "next" from the roadmap flows in.
  const units = phases.flatMap((p) => p.units);

  return { manifest, phases, topics, pages, sequence, units, assessments };
}

// Which sequence entry (topic or guide) a path belongs to, if any.
export function unitForPath(model, path) {
  const meta = model.pages.get(path);
  if (!meta) return null;
  if (meta.topic) return meta.topic;
  if (meta.item && meta.item.kind === 'guide') return meta.item;
  return null;
}

export function prevNext(model, unit) {
  const i = model.sequence.indexOf(unit);
  if (i < 0) return {};
  return { prev: model.sequence[i - 1], next: model.sequence[i + 1] };
}

export function unitPath(unit) {
  return unit.kind === 'topic' ? unit.lesson : unit.path;
}
