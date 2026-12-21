# Security policy

This repository publishes Markdown instructions for AI assistants that design educational applications. The skill is not an executable application. An assistant can still follow instructions using the tools and permissions its host provides.

## What the repository contains

- Markdown: `SKILL.md`, `references/`, `docs/`, one generated standalone edition per language and one README per edition.
- Repository development tools: static checks in `scripts/`, fixtures in `evals/`, unit tests in `tests/` and a GitHub Actions workflow that runs those checks. Loading the skill does not run these tools.
- The skill has no install hooks, build requirement, server component or database of its own. An installer or AI host is a separate application.

## Runtime behaviour

Loading the Markdown does not itself open a network connection or start a process. The instructions can ask the assistant to verify external sources when a task requires it, for example the applicable Czech curriculum (RVP). Whether it can access those sources depends on the client and the tools you allow. `SKILL.md` declares no pre-approved tools. Review the instructions and do not provide personal learner data merely to design an exercise.

Any application produced with the skill has its own security and data-handling requirements. The static linter is not a security audit.

## Installation and verification

- For 2.0.0, use the tagged [README command](README.md). The archived language editions require the v1.6.2 tag.
- Before use, check that your client lists the intended skill and its references are readable. The CLI handles project and user-level installations differently; see its documentation for the chosen mode.
- The manual route needs no installer: copy `SKILL.md`, `references/` and `LICENSE` into the skill directory of your client. See [usage and installation](docs/USAGE.md).
- The generated standalone Markdown is a single file for agents that accept Markdown instructions directly.

Only this repository and its tags are maintained sources. A copy taken from a fork or a mirror is outside this policy.

## Known third-party findings

The Snyk report audited on 14 November 2026 listed `W012: Unverifiable external dependency detected` (MEDIUM) for the English edition. It identified a README installation command that fetches this repository. This describes that report, not a new audit of the working copy.

Third-party report: <https://skills.sh/siberius/learning-methodologies/learning-methodologies/security/snyk>

## Reporting

Send reports to [ludek.susicky@gmail.com](mailto:ludek.susicky@gmail.com). Include the affected file and the version or tag. Do not open a public issue for an unpatched problem.
