# learning-methodologies

[Česky](cs/README.md)

Learning Methodologies is a set of instructions for an AI assistant, not a teaching app. Use it to design or review an educational game, simulation, app or standalone task, including one on paper. When the teaching approach is still open, the assistant can compare options and recommend one without making the decision for you.

[![Skills.sh](https://img.shields.io/badge/skills.sh-Install-blue)](https://skills.sh/siberius/learning-methodologies)

> **Article and background on Vibemaker (in Czech):** [Ať vaše výuková aplikace opravdu učí](https://vibemaker.cz/clanek/vzdelavaci-metodiky-pro-vibekoding/)

[![Learning Methodologies](docs/learning-methodologies.gif)](https://vibemaker.cz/clanek/vzdelavaci-metodiky-pro-vibekoding/)

MIT licensed. The English edition is independent of any national curriculum and does not require runtime AI, accounts or a particular model.

**Version 2.0** keeps the two installable English and Czech editions. Six other languages have their own guides and use the English skill. Each installable package is in a separate folder so it does not install the other edition or development files. The method update adds deliberate review of correct and flawed examples, with verified teacher keys and transfer checks. It is a design aid, not evidence of learning gains.

## Quick start for teachers

Load `learning-methodologies` using the [pinned installation command](#installation-and-quick-start) or give your assistant the [standalone Markdown](learning-methodologies.md). Then open the project or provide the current task. Say what learners should learn and where they get stuck. For example:

> Use `learning-methodologies` to review this game. When a learner makes a mistake, it only says “Incorrect”. Offer two different ways to help them notice what went wrong. For each option, describe what the learner sees and what evidence the teacher gets. Recommend one, but wait for my choice before changing the game. Keep the existing rules and layout.

**Illustration, not a test result.**

**Before:** A learner puts three steps in the wrong order. The game says “Incorrect”.
**After:** The game draws attention to which step must come before another. On a further wrong attempt, it can ask a short question about that order. In a separate check without hints, the teacher can review the first submitted plan and the learner’s reason separately.

For a new game, describe what learners should be able to do. For a paper task, ask for a student sheet and a separate answer key. Neither route requires a fixed sequence or an AI service in the finished activity.


## Why these methods guide development with AI

The skill contains didactic methods suitable for designing educational applications with AI assistance. They shape what a learner does and how the application responds: retrieval governs when to reveal an answer, scaffolding governs help, assessment governs what can be inferred from a result, and learner self-regulation frameworks (e.g. FALR) govern active interaction with AI so learners do not copy answers without thinking. These choices give generated code reviewable learning requirements. Using AI at authoring time does not require an AI service in the finished application. See the [didactic rationale](skills/learning-methodologies/references/didactic-rationale.md) for method-to-behavior examples and limits.

## What it helps you do

- Choose methods from a concrete learning need and classroom context.
- Support learner self-regulation in a shared cognitive space with AI (FALR framework: choice, cognitive pause, evaluation and self-direction) so learners do not copy answers without thinking.
- Design useful help, error feedback and independent practice.
- [Investigate quiz grading errors](skills/learning-methodologies/references/assessment.md#debugging-incorrect-grading) by reproducing the failure and testing the suspected cause before editing the answer key.
- Separate goals, task difficulty, prerequisites and evidence of achievement.
- Build trustworthy simulations and bounded AI tutoring when appropriate.
- Consider accessibility, teacher control, learner data and operating constraints.
- Distinguish a working app, a defensible teaching design and observed learning outcomes.
- Choose a task-appropriate model, effort and serving speed using dated OpenAI, Claude and Gemini guidance, with verification status kept explicit.

Methods include Socratic learning, the Feynman technique, the Zone of Proximal Development and scaffolding, worked examples, retrieval and spaced practice, metacognition, inquiry, role-play, peer and cooperative learning, projects and flipped teaching. They are options selected for the task; installing the skill does not make them mandatory features.

## Installation and Quick Start

Install one language edition with the [Skills CLI](https://github.com/vercel-labs/skills). `-g` selects user-level installation; `-a codex` selects Codex. Replace it with `-a claude-code` for Claude Code, or omit the agent option to choose interactively. Install only the editions you use.

```bash
npx skills add siberius/learning-methodologies@v2.0 --skill learning-methodologies --full-depth -g -a codex
```

The tag selects the published content even if the default branch is newer. After installation, check that your client can see the exact skill name and open a reference. Installation does not prove that the assistant will load it on its own.

To try the skill inside one project, omit `-g` and remove it afterwards with `npx skills remove learning-methodologies`. For a manual setup or a client that accepts Markdown directly, see the [usage guide](docs/USAGE.md).

## Choose an edition

- [SKILL.md](skills/learning-methodologies/SKILL.md) and its adjacent `references/`: native bundle with conditional detail. Keep the files together.
- [learning-methodologies.md](learning-methodologies.md): generated standalone file for agents accepting Markdown instructions directly. It contains the core and all references.

Both formats are built from the same sources. Use one format for a task, not both.

## Documentation

- [Usage and installation](docs/USAGE.md)
- [Teacher guide and example briefs](docs/TEACHERS.md)
- [Version history](CHANGELOG.md)

## Language guides

- [English](README.md) and [Čeština](cs/README.md) have separate installable packages.
- [Deutsch](de/README.md), [Español](es/README.md), [Français](fr/README.md), [Polski](pl/README.md), [Русский](ru/README.md) and [Українська](uk/README.md) use the English package. Ask for the output in your language.
- The previous standalone packages and installation names remain available at [v1.6.2](https://github.com/siberius/learning-methodologies/releases/tag/v1.6.2). See [migration](docs/MIGRATION.md).

The optional [Czech curriculum reference](skills/learning-methodologies/references/czech-curriculum.md) is relevant when designing for the Czech school context. The full Czech edition still includes its core and its own curriculum guidance.

## What it is not

The skill helps design and review an activity. It cannot certify curriculum alignment, accessibility, subject accuracy or learning outcomes. The finished activity can work offline without accounts or an AI service. Do not send personal learner data to a model merely to design an exercise.

## Author

**Luděk Sušický** — biologist, secondary-school and university teacher of computing subjects

- E-mail: [ludek.susicky@gmail.com](mailto:ludek.susicky@gmail.com)
- X: [@ludeksusicky](https://x.com/ludeksusicky)
- LinkedIn: [Luděk Sušický](https://www.linkedin.com/in/ludek-susicky/)
- GitHub: [@siberius](https://github.com/siberius) — more educational projects and open-source applications

## License

MIT, copyright 2026 Luděk Sušický. See [LICENSE](LICENSE). Preserve the copyright and license notice when redistributing any edition. Linked publications retain their own rights.

## Model evaluation

[Test evidence](docs/TEST-EVIDENCE.md) separates static checks, actual model runs and browser behaviour. The [eight-task model protocol](docs/MODEL-EVALUATION.md) has not been run as a complete suite. None of these checks measured learning in a classroom.

[GitHub repository](https://github.com/siberius/learning-methodologies)
