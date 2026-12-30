# Contributing to GDC Parul University

Welcome to **GitHub Developer Community — Parul University (GDC Parul University)**. We appreciate your interest in learning, building, collaborating, and contributing with us.

> **Tagline:** Learn. Build. Collaborate. Contribute.

All participation across GDC Parul University repositories, issues, pull requests, discussions, and events is governed by our [Code of Conduct](https://github.com/GDC-Parul-University/.github/blob/main/CODE_OF_CONDUCT.md). Please read it before getting involved.

---

## Who can contribute

Everyone is welcome to contribute, regardless of experience level—including first-year students, beginner developers, experienced engineers, designers, and technical writers. You do not need write access to a repository to open issues, join discussions, or submit pull requests.

## Types of contributions

- **Code:** Bug fixes, new features, refactoring, automated tests, and build improvements.
- **Documentation:** Fixing typos, clarifying setup instructions, adding tutorials, and improving API or usage docs.
- **Design and assets:** UI improvements, accessibility fixes, and visual resources where requested.
- **Issue triage and reviews:** Reproducing bugs, clarifying issue reports, and giving constructive feedback on open pull requests.

### Beginner-friendly contributions

If you are making your first open-source contribution:

- Look for issues labeled `good first issue` or `documentation`.
- Read our [Getting Started Guide](https://github.com/GDC-Parul-University/.github/blob/main/docs/getting-started.md) and follow the [First Contribution Tutorial](https://github.com/GDC-Parul-University/.github/blob/main/docs/first-contribution.md).
- Ask questions early on the issue thread or in Discussions—maintainers ("The Mergekeepers") are glad to help you scope a change.

---

## Repository-specific instructions take precedence

GDC Parul University hosts projects across multiple programming languages, frameworks, and tools. Do not assume every repository uses the same toolchain, linter, package manager, or test runner.

**Always read the target repository's own `README.md` and `CONTRIBUTING.md` (if present) first.** Where a project specifies its own setup commands, style rules, or branching workflow, those repository-specific instructions take precedence over this organization-wide default guide.

---

## Finding opportunities and checking issues

1. Browse repositories at [github.com/GDC-Parul-University](https://github.com/GDC-Parul-University).
2. Open the **Issues** tab in a repository that interests you.
3. Check whether someone is already assigned or has an open pull request linked to the issue before starting work.
4. For bug fixes or new features, leave a short comment on the issue explaining your intent so maintainers can confirm scope and avoid duplicate effort.

---

## Core Git concepts

If you are new to Git and GitHub, here is how the core workflow pieces fit together:

| Concept | What it is |
| --- | --- |
| **Fork** | Your own personal copy of a GDC repository under your GitHub account. |
| **Clone** | Downloading that forked repository from GitHub onto your local computer. |
| **Branch** | An isolated line of work inside your repository so changes do not affect `main`. |
| **Commit** | A saved snapshot of related file edits with a descriptive message. |
| **Pull Request (PR)** | A request proposing that maintainers review and merge your branch into the upstream repository. |

---

## Step-by-step contribution workflow

### 1. Fork the repository

Click **Fork** on the target repository's GitHub page to create a copy under `https://github.com/<your-username>/<repo-name>`.

### 2. Clone your fork and configure upstream

```bash
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
git remote add upstream https://github.com/GDC-Parul-University/<repo-name>.git
```

Verify your remotes:

```bash
git remote -v
```

### 3. Sync and create a feature branch

Never commit directly to `main` on your fork. Create a descriptive branch instead:

```bash
git fetch upstream
git checkout main
git merge upstream/main
git checkout -b feat/short-descriptive-name
```

Common branch prefixes: `feat/`, `fix/`, `docs/`, `refactor/`, `test/`, `chore/`.

### 4. Follow coding standards and test your changes

- Keep changes focused on a single problem or feature; avoid unrelated edits in the same PR.
- Follow the language formatting, linting, and style guidelines defined by the target repository.
- Run the repository's test suite and build checks locally, and manually verify edge cases where applicable.

### 5. Make meaningful commits

Stage only the files you intend to change and write clear commit messages explaining what changed and why:

```bash
git status
git add <file-or-directory>
git commit -m "docs: clarify local environment setup steps"
```

### 6. Push and open a pull request

```bash
git push -u origin feat/short-descriptive-name
```

On GitHub, open a pull request against the `main` branch (or default target branch) of the `GDC-Parul-University` repository:

- Complete all sections of the [Pull Request Template](https://github.com/GDC-Parul-University/.github/blob/main/PULL_REQUEST_TEMPLATE.md).
- Link the issue it addresses (for example, `Closes #42`).
- Describe how you tested your changes and attach screenshots for visual updates.

---

## Responding to code review and updating your PR

Code review is a collaborative process—feedback is about improving the code, never a judgment on the contributor.

- Read reviewer comments carefully and ask questions if anything is unclear.
- Make requested edits locally on the **same branch**, commit them, and push to your fork—GitHub updates the open pull request automatically:
  ```bash
  git add <updated-files>
  git commit -m "fix: address review feedback on input validation"
  git push
  ```
- Reply to resolved review threads so maintainers know your PR is ready for another look.

---

## Documentation contributions

Documentation improvements are among the highest-impact contributions you can make. Clear setup steps, corrected typos, improved examples, and updated guides help every future contributor. Use the [Documentation Issue Template](https://github.com/GDC-Parul-University/.github/issues/new?template=documentation.yml) when reporting missing or outdated docs, or submit a PR directly for small fixes.

---

## Reporting issues

Before opening a new issue:

1. Search existing open and closed issues to avoid duplicates.
2. Choose the matching issue form (`Bug Report`, `Feature Request`, or `Documentation`).
3. Provide clear reproduction steps, environment details, and error output without exposing private tokens or credentials.

For general questions, check [SUPPORT.md](https://github.com/GDC-Parul-University/.github/blob/main/SUPPORT.md). For security vulnerabilities, follow [SECURITY.md](https://github.com/GDC-Parul-University/.github/blob/main/SECURITY.md) privately.
