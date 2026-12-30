# Contributor Onboarding Guide

Welcome to **GDC Parul University**! Whether this is your very first open-source contribution or your hundredth pull request, this guide walks you through getting set up and shipping your first change.

---

## 1. Prerequisites

Make sure you have the basics ready on your machine:

1. **GitHub Account** — Create a free account at [github.com](https://github.com/) if you don't already have one.
2. **Git** — Install Git and configure your identity locally:
   ```bash
   git config --global user.name "Your Name"
   git config --global user.email "your-email@example.com"
   ```
3. **Code Editor & Runtime** — Install an editor (e.g., VS Code) and any language runtime listed in the target repository's `README.md`.

## 2. Find something to work on

1. Visit the [GDC Parul University organization](https://github.com/GDC-Parul-University) and explore active repositories.
2. Open the **Issues** tab and filter by labels:
   - `good first issue` — Ideal for first-time contributors with clear scope.
   - `documentation` — Great for improving guides, examples, or typos.
   - `help wanted` — Open tasks where maintainers welcome community PRs.
3. Read the issue description and existing comments carefully.
4. Leave a short comment asking to be assigned or briefly describing your plan before you start coding.

## 3. Fork, clone, and create a branch

```bash
# 1. Fork the repository on GitHub, then clone your fork
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>

# 2. Add the original repository as 'upstream' so you can stay up to date
git remote add upstream https://github.com/GDC-Parul-University/<repo-name>.git

# 3. Create a focused working branch from main
git checkout -b docs/fix-setup-typo
```

## 4. Make and verify your changes

- Keep your edits focused on the issue you picked up.
- Follow the project's formatting, linting, and testing commands documented in its `README.md`.
- Review your changes before committing:
  ```bash
  git status
  git diff
  ```

## 5. Commit, push, and open a pull request

```bash
git add <changed-files>
git commit -m "docs: clarify local setup instructions"
git push -u origin docs/fix-setup-typo
```

Then open GitHub in your browser, click **Compare & pull request**, fill in the pull request template, and reference the issue (`Closes #<issue-number>`).

## 6. Collaborate during code review

- Maintainers ("The Mergekeepers") will review your PR and may leave suggestions or questions.
- Treat feedback as collaborative learning—push follow-up commits to the same branch and reply to review comments once addressed.
- Never feel hesitant to ask for clarification if a review comment isn't clear!

## Need help?

Read [SUPPORT.md](../SUPPORT.md) or write to **gdc@paruluniversity.ac.in**.
