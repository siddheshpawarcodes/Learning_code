# Industry skills 4: Git, GitHub and how teams really work

Almost every job and every open-source project uses Git. Knowing it is not optional, and most of the daily workflow is five commands. You can practise everything below in a throwaway folder.

## What Git is

Git records **snapshots** of your project (called commits) so you can go back, compare, and work on several ideas in parallel (branches). **GitHub** is a website that hosts a copy of your repository and adds pull requests, code review and automated checks.

## One-time setup

```bash
git config --global user.name "Your Name"
git config --global user.email "you@users.noreply.github.com"   # GitHub's private address: keeps your real email out of public history
```

## The daily loop

```bash
git status                        # what changed?
git add path/to/file.py           # choose what goes in the next snapshot (avoid blind `git add .`)
git diff --staged                 # read exactly what you are about to commit
git commit -m "Reject negative prices in Cart.add"
git push
```

Read `git diff --staged` **every time**. It is the cheapest code review you will ever get, and it catches debug prints, stray files and accidentally included secrets.

## Branches and pull requests (how work is merged on a team)

```bash
git switch -c fix-negative-price          # new branch for ONE piece of work
# ...edit, test, commit...
git push -u origin fix-negative-price     # then open a Pull Request on GitHub
```

A pull request (PR) is a proposal: "please merge this branch into `main`". Teammates read it, comment, and automated checks (tests, linting) run. After approval it is merged. **Nobody commits straight to `main`** on a healthy team.

Keep PRs **small** (one idea, a few hundred changed lines at most). Small PRs get reviewed fast and carefully; huge ones get skimmed.

## Writing a good commit message

- First line: what the change does, as a command, under about 60 characters: `Add discount codes to Cart.total`.
- Optional body: **why** it was needed, and anything surprising. The diff already shows the how.
- Bad: `fix`, `update`, `changes`, `asdf`.

## `.gitignore` and secrets (read this one twice)

List files Git must never track: `.venv/`, `__pycache__/`, `*.db`, and above all **`.env` files that hold passwords and tokens**. Anything committed to a public repository must be treated as leaked forever, even if you delete it in the next commit, because history keeps it. If you commit a secret by accident: **revoke it first** (generate a new key), then clean up.

## Undoing things safely

| Situation | Command |
|---|---|
| Throw away edits to one file | `git restore file.py` |
| Unstage a file but keep the edits | `git restore --staged file.py` |
| Undo a commit that is already pushed | `git revert <commit>` (adds a new "undo" commit; safe) |
| Rewrite history (`reset --hard`, `push --force`) | Only on your own private branch, and only if you are sure |

## Merge conflicts

A conflict means two people changed the same lines. Git marks both versions in the file (`<<<<<<<`, `=======`, `>>>>>>>`). Open the file, keep the right combination, delete the markers, run the tests, then `git add` and `git commit`. It is routine, not a disaster.

## Code review etiquette

- **As author:** explain what and why in the PR description, run the tests first, review your own diff before asking anyone else, and do not take comments personally. They are about the code.
- **As reviewer:** be specific and kind ("this loop is O(n²); a set would make it O(n)"), separate must-fix from nitpicks, and say what you liked.

## Problems you will meet

- **`403 denied to <some-other-account>` when pushing:** git used a saved login for the wrong GitHub account (common with a work and a personal account on one computer). Check `git remote -v`, put the right username in the remote URL (`https://USERNAME@github.com/USERNAME/repo.git`), and enter that account's token when asked.
- **`rejected ... fetch first`:** someone else pushed first. Run `git pull --rebase`, then push again.
- **"Detached HEAD":** you checked out an old commit. `git switch main` takes you back.

## Practise

1. Create a folder, `git init`, make three commits with good messages, then view them with `git log --oneline`.
2. Create a branch, change a file on the branch and on `main` on the same line, merge, and resolve the conflict.
3. Put a fake `SECRET_KEY=abc` in `.env`, add `.env` to `.gitignore`, and confirm `git status` no longer lists it.
4. Fork a small open-source project, fix a typo in its docs, and open a real pull request.
