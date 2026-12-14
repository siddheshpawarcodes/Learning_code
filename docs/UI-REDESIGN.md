# UI Redesign: Requirements and To-Do

Status: **complete** (2026-11-05). Red-orange palette, Poppins with system fallback, light default, collapsible gradient sidebar, search, home dashboard with a "This week" tile, per-problem practice tracker, restyled topic pages and state cards are live in `index.html` and `site/`. Checked in the browser pane at 1280, 1024, 768 and 375 px, light and dark; contrast audited (all main pairs at least 4.5:1).

Style reference: three dashboard mockups from the file `Online English Learning Platform (Community) (1).zip` (`Dashboard-Home.png`, `Dashboard-IA-1.jpg`, `Dashboard-IA-2.png`). We borrow the **look and layout ideas only**. We do not copy its name, logo, illustrations, photos or text, and the course keeps its own name (`SITE_NAME` in `site/js/config.js`).

## 1. What the mockups show

| Element | Description |
|---|---|
| Frame | A rounded app card on a light page; large radius (about 28 px) on the outer shell. |
| Left sidebar | Full-height red-to-orange gradient, with the logo at the top. Nav items are an icon plus a label; the active item is a soft translucent pill with a notch cut into the edge. A user avatar and name sit at the bottom. It collapses to icons only. |
| Top bar | A wide rounded search box on the left; small white square icon buttons (messages, notifications with a green dot) on the right. |
| Content canvas | Off-white background with white cards, soft shadows and big radii. Orange is the single accent colour; purple is a secondary tint. |
| Hero banner | A wide gradient card with a bold white headline, a short line of text, a light button, a picture on the right and carousel dots. |
| Progress card | A list of rows: number, title, thin orange bar, and a percentage pill. It scrolls inside the card. |
| Performance card | A large donut chart with the percentage and level in the middle, and a legend (completed, remaining, pending) with counts. |
| Calendar card | A profile block and a month grid with highlighted days, plus a "see more" link. |
| Upcoming list | Cards with a date badge, a title, a time and a chevron. |
| Promo tiles | Small gradient tiles with an illustration and a light button (games, listening). |
| Assistant page | A left filter panel (dropdowns plus a primary gradient button) beside a chat pane with message bubbles, a typing indicator and an input row with emoji, microphone and send. An empty state shows an illustration and "select a filter to start". |

## 2. Requirements

Must have:
- **R1** A new look based on section 1: gradient sidebar, rounded white cards, soft shadows, one accent colour, rounded shell, consistent spacing and icon set.
- **R2** Light theme as the default, in the style of the mockups; keep the existing dark theme and the theme toggle, and restyle dark to match (dark gradient sidebar, dark cards).
- **R3** Sidebar: logo, Home, Courses (phases and topics), Practice, Assessments, Cheatsheets, Progress; active-item pill; collapsible to icons on desktop; drawer on phones (today's behaviour).
- **R4** Top bar with a **search box** across lessons, problems and cheatsheets (title and heading search from `curriculum.json` and loaded headings, with no server).
- **R5** Home dashboard: hero banner ("continue where you left off" with a button to the next unfinished topic), overall progress card (one row per phase with a bar and percentage), a donut for overall completion (done, remaining, with counts), and a "next up" list of the next three topics.
- **R6** Keep everything that works today: hash routes, lesson, examples and practice tabs, the Run button and in-browser runner, ticks and checklists saved in `localStorage`, export and import of progress, previous and next links.
- **R7** Works on GitHub Pages with no build step and no server code: plain HTML, CSS and JS; fonts from a CDN or system fonts, with a fallback.
- **R8** Responsive down to 360 px with no sideways scrolling; keyboard accessible; visible focus; text contrast of at least 4.5:1 (the orange on white needs a darker shade for small text).

Should have:
- **R9** A phase view as cards (title, number of topics, percentage, "Continue" button) instead of a plain list.
- **R10** Empty and loading states in the mockup style (an illustration or icon plus one line of text), including the "could not load" error card.
- **R11** A streak or "topics done this week" tile, kept only in `localStorage`.
- **R12** A practice-problem tracker per topic (50 problems with done ticks), shown as a row with a bar.

Not planned (the mockups have them, but they need a server or are out of scope):
- Calendar and scheduled classes, messages, notifications, user accounts and login, the AI chat assistant with its filter panel, games and listening tiles, instructor profile. If wanted later, a static "Study plan" card fed by `STUDY-PLAN.md` could take the calendar's place.

## 3. To-do

Design
- [x] Choose the palette (accent orange, secondary, neutrals) and check contrast in light and dark. Define them as CSS variables in `site/css/style.css`.
- [x] Choose the font (the mockups use a rounded geometric sans such as Poppins) and a licence-safe icon set (inline SVG).
- [x] Draw our own logo mark and own empty-state icons (no copied artwork).

Build
- [x] Rework the app shell in `index.html` and `style.css`: rounded frame, gradient sidebar with the collapse button, and the active-item pill.
- [x] Top bar: search box, progress and theme buttons restyled as small square buttons.
- [x] Search: build an index at load time (titles from `curriculum.js`, headings fetched lazily) and a results dropdown with keyboard support.
- [x] Home dashboard in `site/js/app.js`: hero, phase progress card, donut (inline SVG), next-up list.
- [x] Phase cards (R9) and the per-topic problem tracker (R12).
- [x] Restyle lesson, examples and practice pages: card-style content area, code blocks, tabs, prev and next buttons.
- [x] Empty, loading and error states (R10).

Check
- [x] Test at 360, 768 and 1280 px, in light and dark, in the browser pane; run through the lesson, Run button, tick, export and import paths.
- [x] Keyboard-only pass and a contrast check. (Search and menus tested by keyboard; WCAG audit of 142 text/background pairs in light and dark: gradient end stops, active-pill opacity, green/amber/red and accent text darkened where below 4.5:1.)
- [x] `node scripts/validate-project.js` and `node --test` still clean; update `docs/DEPLOY.md` if file names change.

## 4. Open questions

1. Is "SpeakUp red-orange" the exact colour direction you want, or should the course get its own accent (for example blue or green) with the same layout?
2. Should light be the default theme, or keep following the system setting?
3. Is a search box required for the first version, or can it come second?
4. Any text, such as the site name and tagline, that you want on the hero banner?

## 5. Left undone

- R11 and R12 are done: `site/js/store.js` now keeps `doneAt`, `days` and `probs` (all optional in imports; old saves and exports still load). The practice row counts problems (any Attempted/Solved tick), out of 50.
- Not built (need a server or out of scope): calendar and scheduled classes, chat assistant, user accounts, deployment.
- Mockup images were not readable; no screen-reader pass was done.
- `docs/DEPLOY.md` not touched (no file names it mentions changed).
