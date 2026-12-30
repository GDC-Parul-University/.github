# Git and GitHub Practical Guide

This guide introduces Git and GitHub from the ground up with practical commands you can use on real projects at **GDC Parul University**.

---

## 1. Git versus GitHub

| Tool | What it does | Where it runs |
| --- | --- | --- |
| **Git** | Distributed version control system that tracks file changes, commit history, and branches. | Locally on your computer. |
| **GitHub** | Cloud platform that hosts Git repositories and adds collaboration tools (forks, pull requests, issues, discussions). | Online in your browser / via API. |

You use **Git** to record changes locally and **GitHub** to collaborate and share those changes with others.

---

## 2. Installing Git

- **Windows:** Download from [git-scm.com](https://git-scm.com/downloads) or run `winget install Git.Git`.
- **macOS:** Run `git --version` in Terminal to trigger Xcode Command Line Tools installation, or install via Homebrew (`brew install git`).
- **Linux (Ubuntu/Debian):** Run `sudo apt update && sudo apt install git`.

Verify installation:

```bash
git --version
```

---

## 3. Configuring Git identity

Set your name and email so Git records who authored each commit. Use the same email associated with your GitHub account (or your GitHub no-reply email):

```bash
git config --global user.name "Your Name"
git config --global user.email "your-email@example.com"
```

Check your active configuration:

```bash
git config --list
```

---

## 4. Initializing a repository

To turn a new local folder into a Git repository:

```bash
mkdir my-project
cd my-project
git init -b main
```

- `git init -b main` creates a hidden `.git/` directory and sets the initial branch to `main`.

---

## 5. Cloning a repository

To download an existing remote repository onto your machine:

```bash
git clone https://github.com/<username>/<repository>.git
cd <repository>
```

- `git clone` copies all files, commit history, and sets up the remote named `origin`.

---

## 6. Staging and committing changes

Git saves work in two explicit steps: **staging** (`git add`) and **committing** (`git commit`).

```bash
# Inspect modified, untracked, and staged files
git status

# Review exact line-by-line changes before staging
git diff

# Stage a specific file (or multiple files)
git add README.md

# Commit staged changes with a clear message
git commit -m "docs: add setup prerequisites to README"
```

- Keeping commits focused on one logical change makes code review and debugging much easier.

---

## 7. Pushing and pulling

```bash
# Send your local branch commits to GitHub (origin)
git push -u origin <branch-name>

# Download and merge remote changes into your current branch
git pull origin main
```

- `-u` (short for `--set-upstream`) links your local branch to the remote branch so future `git push` or `git pull` commands need fewer arguments.

---

## 8. Working with branches

Branches let you build features or fix bugs in isolation without touching `main`:

```bash
# List local branches
git branch

# Create and switch to a new branch
git checkout -b feat/add-search-filter
# (or with newer Git versions:)
git switch -c feat/add-search-filter

# Switch back to main
git switch main
```

---

## 9. Merging branches

When work on a branch is ready to combine into another branch locally:

```bash
git switch main
git merge feat/add-search-filter
```

On collaborative GDC repositories, you normally merge via a **Pull Request** on GitHub rather than merging directly into `main`.

---

## 10. Forking and upstream remotes

When you do not have write access to an organization repository, you **fork** it on GitHub first:

1. Click **Fork** on `https://github.com/GDC-Parul-University/<repo>`.
2. Clone **your fork** (`origin`):
   ```bash
   git clone https://github.com/<your-username>/<repo>.git
   cd <repo>
   ```
3. Add the original repository as `upstream`:
   ```bash
   git remote add upstream https://github.com/GDC-Parul-University/<repo>.git
   ```
4. Keep your local `main` synced with `upstream`:
   ```bash
   git fetch upstream
   git switch main
   git merge upstream/main
   ```

---

## 11. Pull requests

A **Pull Request (PR)** proposes merging changes from a branch on your fork into the upstream repository:

1. Push your feature branch to your fork:
   ```bash
   git push -u origin feat/my-change
   ```
2. Open your fork on GitHub and select **Compare & pull request**.
3. Confirm the base repository is `GDC-Parul-University/<repo>` (`main`) and the compare branch is your fork's feature branch.
4. Fill out the PR template clearly and submit.

---

## 12. Resolving merge conflicts

Merge conflicts happen when two branches modify the same lines of a file differently.

1. Sync with the latest target branch:
   ```bash
   git fetch upstream
   git merge upstream/main
   ```
2. Git lists conflicted files in `git status`. Open each file and look for conflict markers:
   ```text
   <<<<<<< HEAD
   Your local change
   =======
   Incoming change from upstream/main
   >>>>>>> upstream/main
   ```
3. Edit the file to keep the correct final content and **remove all conflict markers** (`<<<<<<<`, `=======`, `>>>>>>>`).
4. Stage the resolved file and complete the merge commit:
   ```bash
   git add <resolved-file>
   git commit
   ```
5. Run tests to verify everything still works before pushing (`git push`).

---

## 13. Useful Git commands reference

| Command | Purpose |
| --- | --- |
| `git status` | Show working tree and staging status |
| `git log --oneline -n 10` | View the last 10 commits concisely |
| `git diff` | Inspect unstaged changes |
| `git diff --staged` | Inspect changes staged for commit |
| `git branch -a` | List all local and remote-tracking branches |
| `git remote -v` | Show configured remote repository URLs |
| `git restore <file>` | Discard unstaged changes in a file (destructive) |
| `git stash` / `git stash pop` | Temporarily save and restore uncommitted changes |
