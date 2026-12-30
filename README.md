# `GDC-Parul-University/.github`

Repository documentation and organization-wide community infrastructure for **GitHub Developer Community — Parul University (GDC Parul University)**, Vadodara, Gujarat, India.

> **Tagline:** Learn. Build. Collaborate. Contribute.

---

## Purpose of this repository

In GitHub Organizations, a repository named `.github` serves two distinct roles:

1. **Organization Profile (`profile/README.md`):** GitHub renders [profile/README.md](profile/README.md) as the public landing page for [github.com/GDC-Parul-University](https://github.com/GDC-Parul-University). Its artwork lives alongside it in [profile/assets/](profile/assets/).
2. **Default Community Health Files:** GitHub automatically uses supported community health files placed in this repository (`CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SUPPORT.md`, `SECURITY.md`, `PULL_REQUEST_TEMPLATE.md`, and `.github/ISSUE_TEMPLATE/`) as organization-wide defaults for repositories that do not define their own local versions.

### Important technical distinction

Not every GitHub configuration file is inherited globally from `.github`:

- **Supported defaults (inherited when absent locally):** `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `SUPPORT.md`, `SECURITY.md`, `PULL_REQUEST_TEMPLATE.md`, and `.github/ISSUE_TEMPLATE/` forms.
- **NOT globally inherited (must exist in each target repository):**
  - **GitHub Actions workflows** (`.github/workflows/*.yml`) — must be placed in each repository where automation runs.
  - **`CODEOWNERS` files** — must be configured per repository.
  - **Dependabot configuration** (`.github/dependabot.yml`) — must be configured inside each repository that uses Dependabot.

Repository-specific `CONTRIBUTING.md` or workflow instructions always take precedence over organization-wide defaults.

---

## Directory overview

```text
.github/
├── .github/
│   └── ISSUE_TEMPLATE/
│       ├── bug_report.yml         # Bug report issue form
│       ├── feature_request.yml    # Feature request issue form
│       ├── documentation.yml      # Documentation issue form
│       └── config.yml             # Issue chooser links
├── profile/
│   ├── README.md                  # Public organization profile page
│   └── assets/                    # Profile banners, cards, GIFs, and sources/
├── docs/
│   ├── README.md                  # Documentation hub index
│   ├── getting-started.md         # Newcomer onboarding guide
│   ├── git-github-guide.md        # Practical Git and GitHub command guide
│   ├── open-source-guide.md       # Open-source concepts, licenses, and etiquette
│   ├── first-contribution.md      # Step-by-step first pull request tutorial
│   ├── community-guidelines.md    # Everyday collaboration norms
│   ├── faq.md                     # Frequently asked questions
│   ├── resources.md               # Curated official docs & free learning links
│   └── operations/
│       ├── workshop-planning.md   # Technical workshop planning playbook
│       ├── event-feedback.md      # Reusable post-event feedback framework
│       ├── volunteer-onboarding.md# Volunteer expectations & handover guide
│       └── project-submission.md  # Student project proposal & review process
├── templates/
│   ├── README-template.md         # Starter README for organization projects
│   ├── project-proposal.md        # Proposal template for new community projects
│   ├── bug-report-template.md     # Reusable Markdown bug report template
│   ├── documentation-template.md  # Consistent structure for technical docs
│   └── pull-request-guide.md      # Practical guide to writing clear PRs
├── governance/                    # Proposed community governance (pending approval)
│   ├── community-structure.md     # Proposed roles vs. GitHub permissions
│   ├── roles-and-responsibilities.md
│   ├── moderation-policy.md
│   ├── decision-making.md
│   └── leadership-transition.md
├── scripts/
│   ├── README.md                  # Script maintenance guide
│   ├── generate-assets.py         # Composites profile assets from sources/
│   └── sync-profile.py            # Validates profile/README.md assets and links
├── CODE_OF_CONDUCT.md             # Community Code of Conduct
├── CONTRIBUTING.md                # Organization-wide default contribution guide
├── SUPPORT.md                     # Support channels & Discussions categories
├── SECURITY.md                    # Proposed private vulnerability reporting policy
├── PULL_REQUEST_TEMPLATE.md       # Default pull request template
└── README.md                      # This repository documentation file
```

---

## Documentation structure

- **Newcomers & Contributors:** Start with [docs/getting-started.md](docs/getting-started.md), [docs/git-github-guide.md](docs/git-github-guide.md), and [docs/first-contribution.md](docs/first-contribution.md).
- **Project Maintainers ("The Mergekeepers"):** Use [templates/](templates/README-template.md), [docs/operations/](docs/operations/workshop-planning.md), and the proposed drafts in [governance/](governance/community-structure.md) (marked as pending leadership approval where applicable).
- **Root Health Files:** [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), [CONTRIBUTING.md](CONTRIBUTING.md), [SUPPORT.md](SUPPORT.md), [SECURITY.md](SECURITY.md), and [PULL_REQUEST_TEMPLATE.md](PULL_REQUEST_TEMPLATE.md).

---

## Asset management

- All organization profile visuals live in `profile/assets/`, keeping `./assets/...` references inside [profile/README.md](profile/README.md) self-contained and preserving both desktop (`gdc-hero.jpg`, `gdc-hero.gif`) and mobile (`gdc-hero-mobile.jpg`, `gdc-hero-mobile.gif`) hero variants.
- Master illustrations live in `profile/assets/sources/`. Do not duplicate assets elsewhere in the repository or replace official community artwork unnecessarily.
- Run `python scripts/sync-profile.py --check` after editing [profile/README.md](profile/README.md) or moving assets to verify that every referenced image exists and links remain intact.

---

## Contributing & maintenance expectations

- Contributions to documentation, templates, and guides are welcome via pull request—see [CONTRIBUTING.md](CONTRIBUTING.md) first.
- Keep guides practical, accurate, and free of unverified claims, personal credentials, or duplicate instructions.
- Validate internal links, YAML issue forms, and `python scripts/sync-profile.py --check` before merging updates.
- Official contact: **[gdc@paruluniversity.ac.in](mailto:gdc@paruluniversity.ac.in)**.
