# Hosting the course on GitHub Pages

The site is static: `index.html` plus `site/`, and it reads the lessons straight from the repository folders (`curriculum.json`, `*/lesson.md`, `examples.js`, `problems.md`, `assessments/`, `cheatsheets/`). `.nojekyll` stops GitHub from processing the files. Links use `#/...` routes, so no server rewrite rules are needed.

1. Create a GitHub repository and push this folder to its `main` branch.
2. In the repository, open **Settings > Pages** and set **Source** to **GitHub Actions**.
3. Push. The workflow `.github/workflows/pages.yml` runs the full validator (`node scripts/validate-project.js --run`) and, if it passes, publishes the site at `https://<user>.github.io/<repo>/`.
4. Optional: set `REPO_URL` in `site/js/config.js` to the repository address and `SITE_NAME` to the name you want in the header.

Without Actions you can instead choose **Deploy from a branch** (`main`, folder `/ (root)`) in Settings > Pages.

Preview locally from this folder with `node scripts/serve.js` (port 8000; pass another port as an argument) and open `http://localhost:8000/`. This server sends `Cache-Control: no-store`, so the browser never shows stale CSS or JavaScript. (`python3 -m http.server` also works, but Chrome may keep an old cached copy of the site files after they change: press Cmd+Shift+R if the page looks unstyled.) Opening `index.html` by double-click does not work, because browsers block `fetch` from `file://`.

## Secrets and machine-only settings

Anything secret or specific to one computer (a GitHub token, your GitHub user and repository name, the preview port) goes in `.env.local`, which is git-ignored. Create it with `cp .env.example .env.local`; `.env.example` is the committed template and must never hold real values. `scripts/serve.js` reads `PORT` from it and refuses to serve dotfiles. Never put secrets in `site/js/config.js`: everything under `site/` is public once deployed.

Progress ticks are stored in each learner's browser (`localStorage`) and can be exported and imported from the Progress menu.
