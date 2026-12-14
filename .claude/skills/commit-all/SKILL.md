---
name: commit-all
description: >
  Inspect every current change in the repo (staged, unstaged, and untracked) and create
  one clean Git commit authored as the user. TRIGGER when the user asks to commit all
  changes, wants a clean/proper commit of everything currently modified, says "commit
  this" / "commit everything" / "create a commit" with no narrower scope given, or
  invokes `/commit-all`. Not for partial/selective commits, amends, or multi-commit
  splits unless the user explicitly asks for those instead.
---

# Commit All Changes

Create a clean Git commit containing the user's current changes, as the author.

## Objective

Understand ALL current changes and commit them in one commit whose message accurately
describes the overall purpose — without being unnecessarily long or vague.

## Required workflow

1. Check the repository status.

2. Inspect all changes: modified, added, deleted, renamed, and untracked files.

3. Review the actual diff before writing a message. Do not generate a commit message
   from `git status` alone.

4. Determine the primary purpose of the changes. Group related changes conceptually
   rather than describing every individual file — if the diff spans clearly unrelated
   threads (e.g. a bug fix plus unrelated UI polish), name each thread briefly rather
   than picking only one.

5. Stage everything:

   ```
   git add -A
   ```

6. Before committing, verify what is staged:

   ```
   git diff --cached --stat
   git diff --cached
   ```

7. Write the commit message per the rules below, then commit the staged changes.

8. Verify the commit succeeded:

   ```
   git status
   git log -1 --oneline
   ```

9. Report the commit hash, the message, and a short summary of what was committed.
   Do not dump the entire diff unless explicitly requested.

## Commit message rules

- Write it as the author/user, imperative style.
- Subject concise, normally ~50–72 characters when practical.
- Subject must describe the actual change — never vague filler like "update",
  "changes", "fixes", "misc changes", "work", or "stuff".
- Don't mention individual files unless that's important to understand the change.
- Don't pad the message with unnecessary detail or multiple paragraphs.
- If the change is substantial, add a short body explaining the important context or
  behavior — not a restatement of the diff.
- Prefer one clear commit describing the overall work over a list of unrelated
  mini-descriptions.

Use a conventional-commit type when it clearly fits (`feat:`, `fix:`, `refactor:`,
`ui:`, `perf:`, `docs:`, `test:`, `chore:`); don't force one if it doesn't.

Good:

- `feat: improve camera window alignment experience`
- `fix: prevent measurement fields from overflowing on mobile`
- `refactor: simplify item design canvas rendering`

Bad:

- `update code`, `fixed stuff`, `changes`, `misc updates`, `work done`

## Important rules

- NEVER push to a remote repository.
- NEVER amend an existing commit unless explicitly instructed.
- NEVER reset, revert, discard, or overwrite the user's changes.
- NEVER use `git clean`.
- NEVER modify source code merely to make the commit possible.
- NEVER skip reviewing the diff.
- NEVER create multiple commits unless explicitly instructed.
- Commit ALL current changes by default.
- If there are no changes to commit, clearly report that there is nothing to commit.
- If Git reports a merge/rebase/cherry-pick conflict or other state that makes
  committing unsafe, STOP and explain the situation instead of attempting destructive
  recovery.
- If a pre-commit hook fails, inspect and report the failure. Do not bypass hooks with
  `--no-verify` unless explicitly instructed. Fix the underlying issue, re-stage, and
  create a new commit rather than amending.
- Before staging, if anything in `git status` looks suspicious (a filename that might
  hold secrets, an unfamiliar file/branch that could be someone else's in-progress
  work), double-check its contents before including it.

## Final response format

Committed successfully.

Commit: `<hash>`
Message: `<commit message>`

Summary:

- `<short description>`
- `<short description>`
