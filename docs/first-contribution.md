# Your First Contribution — Step-by-Step Tutorial

This tutorial walks you through making your very first open-source contribution at **GDC Parul University**, using a safe, practical example: improving a project's documentation.

No prior open-source experience is required.

---

## Overview of the steps

1. Find a repository and an open issue
2. Read the project's contribution guidelines
3. Fork and clone the repository
4. Create a working branch
5. Edit the documentation file and verify your diff
6. Commit and push your branch
7. Open a pull request and respond to feedback

---

## Step 1: Find an appropriate repository

1. Go to [github.com/GDC-Parul-University](https://github.com/GDC-Parul-University).
2. Choose a repository that interests you and open its **Issues** tab.
3. Look for issues labeled `good first issue` or `documentation`.
4. Read the issue carefully and leave a comment such as:
   > *"Hi! I'd like to work on this documentation improvement. Is it still open?"*

Wait for a maintainer to confirm (or pick an unassigned starter issue) before spending time on large edits.

---

## Step 2: Read the contribution guidelines

Before making any edits, read:

- The repository's own `README.md` and `CONTRIBUTING.md` (if present).
- GDC's default [CONTRIBUTING.md](../CONTRIBUTING.md) and [CODE_OF_CONDUCT.md](../CODE_OF_CONDUCT.md).

---

## Step 3: Fork and clone the repository

1. On the repository's GitHub page, click **Fork** (top right) to copy it to your personal GitHub account.
2. Open your terminal and clone **your fork**:
   ```bash
   git clone https://github.com/<your-username>/<repo-name>.git
   cd <repo-name>
   ```
3. Link the original GDC repository as `upstream`:
   ```bash
   git remote add upstream https://github.com/GDC-Parul-University/<repo-name>.git
   ```

---

## Step 4: Create a branch

Never make edits directly on `main`. Create a descriptive branch for your documentation fix:

```bash
git fetch upstream
git checkout main
git merge upstream/main
git checkout -b docs/clarify-setup-steps
```

---

## Step 5: Edit the file and review your changes

Open the target Markdown file (for example, `README.md` or a guide inside `docs/`) in your editor and make your improvement—such as fixing a broken relative link, clarifying a command, or adding missing prerequisite details.

Preview your Markdown formatting and inspect your exact changes with Git:

```bash
git status
git diff
```

Confirm that only the intended lines were modified and no stray files were created.

---

## Step 6: Commit and push

Stage your edited file, create a clear commit, and push the branch to your fork (`origin`):

```bash
git add <path/to/edited-file.md>
git commit -m "docs: clarify local setup prerequisites"
git push -u origin docs/clarify-setup-steps
```

---

## Step 7: Create a pull request

1. Visit your forked repository on GitHub; you will see a banner to **Compare & pull request**.
2. Verify the target is `GDC-Parul-University/<repo-name>` (`main`) and the source is your branch (`docs/clarify-setup-steps`).
3. Fill out the pull request template clearly:
   - Summarize what you updated and why.
   - Reference the issue (`Closes #<issue-number>`).
   - Note how you verified links or formatting.
4. Click **Create pull request**.

---

## Step 8: Respond to review feedback

After you open the PR, a maintainer will review your changes. If they suggest an adjustment:

1. Edit the file locally on the **same branch** (`docs/clarify-setup-steps`).
2. Commit and push the update:
   ```bash
   git add <path/to/edited-file.md>
   git commit -m "docs: apply review suggestions"
   git push
   ```
3. Reply on the pull request thread to let the reviewer know it is ready for another look.

Once approved and merged—congratulations on your first open-source contribution!
