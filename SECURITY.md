# Security Policy

> **Status note:** This security policy describes proposed handling practices for **GitHub Developer Community — Parul University (GDC Parul University)** and requires review by organization maintainers before formal adoption.
>
> **Configuration note:** Before publishing or relying on this policy in production repositories, organization owners must verify that **[gdc@paruluniversity.ac.in](mailto:gdc@paruluniversity.ac.in)** is actively monitored for security reports (or update this document with a dedicated security mailbox).

---

## What qualifies as a security vulnerability

Examples of issues that should be reported privately include:

- Authentication, authorization, or access-control bypasses in community apps or services.
- Exposed secrets, API keys, credentials, or private tokens in repositories or deployments.
- Injection vulnerabilities (SQL injection, XSS, command injection, template injection).
- Remote code execution, privilege escalation, or unsafe deserialization.
- Sensitive user or student data exposure.
- Vulnerable dependencies with a concrete exploit path in a GDC repository.

Non-security bugs (UI glitches, broken links, feature requests, or general build errors) should be reported through normal repository Issues instead.

---

## Reporting a vulnerability privately

**Never publish vulnerability details, exploit steps, or sensitive findings in public GitHub Issues, Pull Requests, or Discussions.**

Report suspected vulnerabilities privately via email:

- **Proposed contact:** [gdc@paruluniversity.ac.in](mailto:gdc@paruluniversity.ac.in) *(verify active monitoring prior to adoption)*
- **Recommended subject:** `[SECURITY] <repository-name>: <brief summary>`

### What to include in your report

Please share enough information for maintainers to reproduce and assess the issue:

- Affected repository name, branch, commit SHA, or URL.
- Clear description of the vulnerability and potential impact.
- Step-by-step reproduction instructions or a minimal proof of concept.
- Relevant logs or screenshots with any unrelated personal data redacted.
- Suggested remediation or patch ideas, if available.

### What reporters should avoid disclosing publicly

Until maintainers have investigated and confirmed a fix or mitigation, please avoid sharing:

- Public exploit code or reproducible attack steps.
- Screenshots containing credentials, tokens, or private user data.
- Public announcements in GitHub Issues, Discussions, social media, or community chats.

---

## Responsible disclosure and maintainer handling

- Reporters should act in good faith, test only against authorized or local environments, and avoid accessing, modifying, or deleting anyone else's data or performing denial-of-service testing.
- Upon receiving a report, maintainers should acknowledge receipt, verify and reproduce the issue privately, coordinate a fix or mitigation, and keep the reporter informed of remediation status.
- Specific response timelines and confidentiality commitments are not fixed in this document until formally approved by GDC Parul University leadership.
