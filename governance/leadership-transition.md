# Leadership Transition & Continuity Guide (Proposed)

> **Governance status:** This continuity guide outlines **proposed** practices for **GDC Parul University** leadership transitions and is **pending formal approval**.
>
> **Security reminder:** Never store passwords, recovery codes, API keys, personal phone numbers, or private account credentials in this file or anywhere in Git history.

---

## Why continuity matters

Student-led developer communities rotate leadership regularly as cohorts graduate or step back. Clear handover practices prevent locked-out repositories, lost institutional knowledge, and unmaintained projects.

---

## 1. Maintaining organization access

- **Minimum two owners:** Ensure the `GDC-Parul-University` GitHub organization always has **at least two active, trusted organization owners** so no single departure can lock the organization.
- **Two-factor authentication (2FA):** Require organization owners and maintainers to enable 2FA on their personal GitHub accounts.
- **Individual accounts only:** Use personal GitHub accounts assigned to organization roles rather than shared login credentials.

## 2. Reviewing repository permissions

During each semester or leadership transition:

1. Audit the list of GitHub **Organization Owners**, **Teams**, and **Outside Collaborators**.
2. Confirm every active repository has at least one active maintainer responsible for reviewing PRs and triaging issues.
3. Downgrade or remove elevated `Admin` / `Owner` / `Maintain` permissions for outgoing leaders who are no longer actively maintaining repositories, keeping them as regular alumni contributors if they wish.

## 3. Managing community email access

- Verify who holds authorized access to **[gdc@paruluniversity.ac.in](mailto:gdc@paruluniversity.ac.in)** through Parul University's official administrative channel.
- During handovers, follow university IT/faculty procedures to grant access to incoming leads and revoke access for outgoing leads—never share credentials via plain text messages or repositories.

## 4. Transferring operational responsibilities

Use a structured handover checklist between outgoing and incoming maintainers:

- Walk through active repositories, open issues, and in-progress pull requests.
- Review open Discussions threads, pending project proposals, and any active community initiatives.
- Introduce incoming maintainers in the **Announcements** Discussion category so the community knows who is stewarding repositories.

## 5. Preserving institutional knowledge and updating docs

- Keep all operational playbooks, templates, and governance notes inside version-controlled repositories (`docs/`, `governance/`, `templates/`) rather than private chats or local drives.
- Update `.github` documentation whenever repository links, Discussion URLs, or workflows change.
- Run `python scripts/sync-profile.py --check` after any profile or asset maintenance to ensure the organization profile stays healthy.
