// ---------------------------------------------------------------------------
// SITE SETTINGS: the only place you need to edit to brand the site.
// ---------------------------------------------------------------------------

// Name shown in the header, the browser tab and the home page. Replace later.
export const SITE_NAME = 'JS + DSA Course';

// One-line tagline shown on the home page.
export const SITE_TAGLINE = 'Learn JavaScript, Python and data structures & algorithms, one small step at a time.';

// Link to the GitHub repository, e.g. 'https://github.com/your-name/your-repo'.
// Leave empty until you know it; the footer shows a placeholder instead.
export const REPO_URL = 'https://github.com/siddheshpawarcodes/Learning_code';

// Longest a single "Run" may take before the code runner stops it.
export const RUN_TIMEOUT_MS = 3000;

// ---------------------------------------------------------------------------
// PYTHON IN THE BROWSER (Pyodide = the real CPython compiled to WebAssembly)
// ---------------------------------------------------------------------------
// The runtime is only downloaded the first time someone presses Run on a Python lesson.
// It is pinned to one exact version, and the loader script is checked against this SHA-384
// checksum before it is allowed to run. To upgrade: change the version, then recompute the
// checksum with:
//   curl -s <PYODIDE_BASE>pyodide.js | openssl dgst -sha384 -binary | openssl base64 -A
export const PYODIDE_BASE = 'https://cdn.jsdelivr.net/pyodide/v0.27.7/full/';
export const PYODIDE_SRI = 'sha384-90so5tCKvl0xs9agU29IMKlAVzhfzFX7QO//YxQkRhJG58bBZrFN+2ZTRB026X5X';

// Longest a single Python run may take once the runtime is loaded (the download is not counted).
export const PY_RUN_TIMEOUT_MS = 15000;
