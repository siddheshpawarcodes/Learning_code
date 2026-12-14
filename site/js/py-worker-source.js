// The code that runs INSIDE the Python Web Worker. Like worker-source.js it is turned into text with
// Function.prototype.toString() and loaded from a Blob URL, so it must not reference anything outside
// this function. One worker is kept alive between runs so the runtime downloads and starts only once.
//
// Messages out:  { t: 'status', text }   progress while the runtime or a package loads
//                { t: 'started' }        the code is now running (the run timer starts here)
//                { t: 'out', level, text }   one line printed by the program
//                { t: 'error', kind, text }  kind 'python' (traceback) or 'runtime' (could not load)
//                { t: 'done', ms }
export function pyWorkerMain() {
  'use strict';
  const post = (m) => self.postMessage(m);
  let pyodide = null;
  let loading = null;

  async function loadRuntime(cfg) {
    post({ t: 'status', text: 'Loading Python (the first run downloads about 10 MB)...' });
    const res = await fetch(cfg.base + 'pyodide.js');
    if (!res.ok) throw new Error('The Python runtime could not be downloaded (HTTP ' + res.status + ').');
    const bytes = await res.arrayBuffer();
    const digest = new Uint8Array(await crypto.subtle.digest('SHA-384', bytes));
    let bin = '';
    for (const b of digest) bin += String.fromCharCode(b);
    if ('sha384-' + btoa(bin) !== cfg.integrity) {
      throw new Error('The downloaded Python runtime did not match its expected checksum, so it was not run.');
    }
    const url = URL.createObjectURL(new Blob([bytes], { type: 'text/javascript' }));
    importScripts(url);
    URL.revokeObjectURL(url);
    pyodide = await self.loadPyodide({ indexURL: cfg.base });
  }

  // Drop the runtime's own frames from a traceback and name the learner's file.
  function cleanTraceback(message, name) {
    return message
      .replace(/^ {2}File "[^"]*pyodide[^"]*", line \d+, in .*\n(?: {4}.*\n)*/gm, '')
      .replace(/File "<exec>"/g, 'File "' + name + '"')
      .trim();
  }

  self.onmessage = async (ev) => {
    const { code, name, cfg } = ev.data;
    try {
      if (!pyodide) {
        loading = loading || loadRuntime(cfg);
        await loading;
      }
    } catch (e) {
      loading = null;
      post({ t: 'error', kind: 'runtime', text: e && e.message ? e.message : String(e) });
      return;
    }
    try {
      pyodide.setStdout({ batched: (s) => post({ t: 'out', level: 'log', text: s }) });
      pyodide.setStderr({ batched: (s) => post({ t: 'out', level: 'warn', text: s }) });
      pyodide.setStdin({ stdin: () => null }); // input() sees end-of-file instead of freezing the worker
      // Standard-library extras (sqlite3, ...) and bundled packages (sqlalchemy, ...) are fetched on demand.
      await pyodide.loadPackagesFromImports(code, {
        messageCallback: (m) => post({ t: 'status', text: m }),
        errorCallback: () => {},
      });
      post({ t: 'started' });
      const t0 = performance.now();
      const scope = pyodide.globals.get('dict')();
      scope.set('__name__', '__main__');
      try {
        pyodide.runPython(code, { globals: scope, filename: name });
      } finally {
        scope.destroy();
        pyodide.runPython('import sys\nsys.stdout.flush()\nsys.stderr.flush()');
      }
      post({ t: 'done', ms: performance.now() - t0 });
    } catch (e) {
      const text = e && e.message ? e.message : String(e);
      post({ t: 'error', kind: e && typeof e.type === 'string' ? 'python' : 'runtime', text: cleanTraceback(text, name) });
    }
  };
}
