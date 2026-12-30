# Detailed Contribution Guide

This guide covers the engineering workflow and quality standards shared across **GDC Parul University** repositories.

---

## Branching conventions

Keep branch names short, lowercase, and descriptive using a prefix that matches the work:

- `feat/<short-topic>` — New features or capabilities
- `fix/<short-topic>` — Bug fixes
- `docs/<short-topic>` — Documentation or guide updates
- `chore/<short-topic>` — Maintenance, CI, or tooling updates
- `refactor/<short-topic>` — Structural improvements without changing external behavior

## Commit messages

We encourage [Conventional Commits](https://www.conventionalcommits.org/) so changelogs and git history stay readable:

```text
<type>(optional-scope): <short imperative summary>
```

Examples:
- `feat(auth): add campus email domain check`
- `fix(cli): handle missing config file gracefully`
- `docs: add contributor onboarding guide`

## Keeping your branch up to date

Before opening or updating a pull request, sync with `upstream/main`:

```bash
git fetch upstream
git rebase upstream/main
```

## Pull request guidelines

1. **One concern per PR:** Split unrelated fixes or features into separate pull requests.
2. **Verify locally:** Run the project's test suite, linter, or build checks after your final edit.
3. **Explain the why:** Summarize what changed, why it was needed, and how you tested it in the PR description.
4. **Visual proof:** For UI, asset, or README changes, attach before/after screenshots when helpful.
5. **Respectful collaboration:** All discussions and reviews are governed by our [Code of Conduct](../CODE_OF_CONDUCT.md).

## Issue triage & lifecycle

- **`triage`**: Newly filed issues awaiting maintainer reproduction or scoping.
- **`good first issue`**: Well-defined, beginner-friendly tasks.
- **`help wanted`**: Scoped tasks open for any contributor to claim.
- **`bug` / `enhancement`**: Confirmed issues ready for implementation.
