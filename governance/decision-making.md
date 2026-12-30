# Decision-Making Process (Proposed)

> **Governance status:** This decision-making workflow is a **proposed** community practice for **GDC Parul University** and is **pending leadership review and approval**.

---

## Core principles

- **Open by default:** Proposals, technical choices, and community improvements should be discussed publicly in Issues or Discussions whenever privacy is not required.
- **Documented reasoning:** Record *why* a decision was made—not just the final choice—so future student cohorts understand the context.
- **Rough consensus over bureaucracy:** Keep routine decisions lightweight while giving larger architectural or policy changes time for community feedback.

---

## How different decisions are handled

### 1. Community suggestions & feedback

- **Where:** **Ideas & Feedback** category in GitHub Discussions (or an issue in `.github` for documentation/template changes).
- **Process:** Share the problem and proposed improvement, invite comments from members and maintainers, refine based on feedback, and document the outcome on the thread.

### 2. Project proposals

- **Where:** Follow [Project Submission](../docs/operations/project-submission.md) using the [Project Proposal Template](../templates/project-proposal.md).
- **Process:** Proposals are reviewed by maintainers ("The Mergekeepers") for scope, feasibility, and alignment with community focus before an organization repository is created. Proposals are not automatically approved.

### 3. Technical decisions inside repositories

- **Small changes (bug fixes, typos, scoped enhancements):** Decided directly in the issue or pull request by repository maintainers.
- **Larger changes (new dependencies, breaking API/schema shifts, architecture changes):** Open a dedicated issue outlining the problem, trade-offs, and alternatives considered before submitting a large PR.

### 4. Polls and community input

- Use the **Polls** Discussion category when gathering non-binding community preferences (such as workshop topic interest or session feedback).

### 5. Leadership and governance decisions

- Changes affecting organization-wide policies (`CODE_OF_CONDUCT.md`, `SECURITY.md`, governance files, or moderation escalations) require review by **The Mergekeepers** and organization owners, with significant updates announced clearly in **Announcements**.
- If consensus cannot be reached on a maintainer decision, organization owners make the final tie-breaking decision and summarize the rationale.
