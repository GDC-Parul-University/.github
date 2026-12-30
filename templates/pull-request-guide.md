# Pull Request Guide

Writing a clear pull request makes review faster, reduces back-and-forth, and creates a useful record in repository history.

---

## What makes a high-quality pull request

1. **Focused scope:** Solve one issue or implement one logical feature per pull request.
2. **Verified locally:** Run the repository's tests, linters, and build checks before opening the PR.
3. **Clear context:** Explain **why** the change is needed, not just which lines moved.
4. **Clean diff:** Avoid unrelated formatting changes, leftover debug statements, or committed secrets.

---

## Writing a strong PR description

### Weak example

> Fixed bug in script.

### Strong example

> **Summary:** Handle missing config files gracefully in `sync.py` instead of raising an unhandled `FileNotFoundError`.
>
> **Motivation:** New contributors running the check before initializing local configuration hit a raw traceback.
>
> **Changes made:**
> - Added an existence check before reading `config.json`.
> - Printed an actionable error message pointing to the setup guide.
> - Added a unit test covering the missing-file path.
>
> **Related issue:** Closes #24
>
> **Testing performed:** Ran `pytest tests/test_sync.py` (all 6 tests passed).

---

## Review expectations

### For contributors

- Review your own diff on GitHub right after opening the PR to catch stray edits early.
- Respond politely to every review comment, ask for clarification when needed, and push fixes to the same branch rather than opening a duplicate PR.
- Keep your branch up to date with `main` if merge conflicts arise.

### For reviewers

- Focus feedback on correctness, clarity, maintainability, and adherence to project scope.
- Distinguish blocking issues (`must fix`) from optional suggestions (`nit` or `optional`).
- Explain the reasoning behind requested changes so contributors learn from the review.
