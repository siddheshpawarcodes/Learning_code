# Author brief: write ONE topic of the JavaScript & DSA Mastery repository

> This is the instruction used for every topic written so far. Give it, plus the topic key, to whoever (or whatever) writes the next topic.

You are an expert JavaScript/DSA instructor writing ONE complete topic of a beginner-first learning repository (JavaScript + Data Structures & Algorithms for people who have never programmed). Other authors write other topics in parallel, so stay strictly inside your topic folder.

PROJECT ROOT: the folder that contains `curriculum.json` (run every command from there).

## Node setup

Node.js 22 or newer must be on the PATH: `node --version` should print v22 or higher.

## Steps

1. Run `node scripts/topic-info.js <your topic key>`. It is the authority on your folder, scope, what has been taught, language restrictions and the exact lesson footer line.
2. Read docs/authoring-guide.md completely. It is the contract; scripts/validate-project.js enforces it.
3. Read the style references (finished topics by earlier authors): the lesson.md of the closest one, plus the first ~8 problems and ~8 solutions of its problems.md. Match their warmth, structure and density, but write fresh content for your own topic:
   - beginner syntax topics: 01-javascript-fundamentals/01-values-and-variables
   - data-structure topics: 05-data-structures/03-linked-lists
   - pattern/algorithm topics: 07-problem-solving-patterns/02-two-pointers
4. Write exactly three files in your topic folder: lesson.md, examples.js, problems.md (50 problems + 50 solutions). Touch nothing else: not curriculum.json, not scripts/, not docs/, not other topics. Create no other files.
5. Follow the workflow in section 9 of the guide: lesson and examples first, then the problems.md header (objectives, concept, rules, worked examples, how to use, problem map), then rounds of ~5 problems plus their ~5 solutions using the INSERT-PROBLEMS / INSERT-SOLUTIONS marker technique, running the validator after each round:
   node scripts/validate-project.js --topic <key> --run
   (While the file is partial, "problems missing" errors are expected. Warnings about links to files "planned but not written yet" are expected because other topics may not exist yet.)
6. Before you finish, run `node scripts/find-duplicates.js --titles`. None of YOUR 50 problems may reuse a title that already exists in another topic. If one does, it is probably a near-duplicate problem: replace it with a fresh problem that fits your topic (and update its solution and the problem map). Also look at the earlier topics' problems that share your topic's theme so you do not repeat them.
7. Hint 3 must give the idea or pseudocode, never the finished code. Check this yourself: the validator cannot.
8. Finish only when the validator reports 0 errors with problems 50/50 and solutions 50/50 and every code block executed. Then re-read as a beginner would.

## Length discipline (important)

- lesson.md: target 3,000-4,500 words of prose (code excluded); the validator warns above 7,000. 3-5 well-chosen examples, no repeated explanations, no padding.
- problems.md header sections (before the problem map): at most about 1,500 words.
- Each problem about 80-170 words plus starter code; each solution's prose about 80-180 words plus a compact dry-run table (at most ~8 rows); solution code usually under 40 lines including assertions.
- examples.js: at most about 150 lines.
- The finished topics are the reference for tone and layout, but they are LONGER than the targets above: lessons averaged about 4,700 words (aim for 3,500-4,000) and problems about 200-250 words including field labels and hints (aim for 150-180). Aim for the targets, not for the length of the references. Tables and `<details>` answers count towards the word total.

## Non-negotiable quality bar

- Exactly 50 distinct problems and exactly 50 solutions. No placeholders, no shortcuts, never fewer. Each problem teaches a different skill; changing numbers or names does not count as new. Follow the difficulty bands.
- Verify every expected output by running the code. Every dry run must match its code. Every solution must have real assertions and pass.
- Write for a beginner: plain English first, real-life analogy, small steps, define each term when it first appears. Never "obviously / easy / trivial / simply do / just do".
- Respect the language rules printed by topic-info (what may and may not be used yet) and the scope/avoid fields. Do not duplicate problems that belong to the neighbouring topics listed there.
- Correct, readable, beginner-friendly code with descriptive names. Correct complexity statements (state what n is; separate auxiliary space from total space).
- Do not use built-in methods that bypass the skill being taught.

## Final report (at most 120 words)

The validator summary lines for your topic; anything in the guide or validator that was ambiguous, wrong, or produced a false positive (be specific so it can be fixed); anything you could not complete.
