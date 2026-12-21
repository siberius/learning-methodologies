# Usage and installation

## Select the right entry point

Use the skill for a new educational application, a substantive change to its learning design or a review of that design. It also has a shorter route for one learning task, including a paper task, when the activity, support or assessment needs a teaching decision. A cosmetic edit or ordinary bug fix does not require a teaching redesign.

Provide the learners, goal, context and practical constraints you know. The agent should use existing information and ask about material context gaps and unresolved teaching choices. It should not repeat a fixed audience-and-tone interview or request approval for routine design choices already covered by your brief.

## Guided decisions during creation

When a teaching decision affects how learners work, ask for a few suitable options, concrete examples and a recommendation. The assistant can build on choices it can see in the chat or project. Say “choose routine decisions for me” to delegate within the current task. A small offline activity does not need additional infrastructure.

## Installation via skills.sh CLI

Install one language edition with the [Skills CLI](https://github.com/vercel-labs/skills). `-g` selects user-level installation; `-a codex` selects Codex. Replace it with `-a claude-code` for Claude Code, or omit the agent option to choose interactively. Install only the editions you use.

```bash
npx skills add siberius/learning-methodologies@v2.0.0 --skill learning-methodologies --full-depth -g -a codex
```

The version tag selects **2.0.0**. The example uses a user-level installation; project and user-level installations are managed separately by the CLI. Use the CLI documentation for the chosen mode. To check a setup, confirm that your client lists the intended skill and that the assistant can open a reference from it. That does not yet test automatic loading.

For one project, omit `-g` and remove the copy afterwards with `npx skills remove learning-methodologies`. Use a pinned copy that you can inspect before giving the assistant a task.

## Native skill bundle

Keep `SKILL.md`, `LICENSE` and `references/` in the same skill directory, normally named `learning-methodologies`. Use your client's supported skill installation mechanism. The presence of a Markdown file somewhere on disk does not itself guarantee automatic discovery.

For clients using `~/.agents/skills`, one possible destination is:

```text
~/.agents/skills/learning-methodologies/
  SKILL.md
  references/
  LICENSE
```

For Claude Code, the equivalent directory is commonly `~/.claude/skills/learning-methodologies/`. Preserve existing user files; inspect conflicts before installing. Confirm discovery in the actual client. Do not treat installation as proof that an agent used the skill.

## Standalone Markdown

Give an instruction-capable agent the generated `learning-methodologies.md` and explicitly ask it to use that file for the task. It includes the conditional references as embedded sections and has no relative-file dependencies. This route loads more text up front but needs only one instruction file.

Model names are not installation mechanisms. Compatibility depends on the host application's ability to load and follow Markdown instructions, its tools and its permissions.

## Work according to need

| Need | Relevant guidance |
|---|---|
| Tutor modes, resumable learning and checkpoints | `references/tutor-state.md` |
| Why a method fits and how it changes app behavior | `references/didactic-rationale.md` |
| Overall design, review or scope | Core in `SKILL.md` |
| Ambiguous help, alternative answers or curriculum claims | `references/decision-examples.md` |
| Method selection, help or progression | `references/methods.md` |
| Scoring, rubrics, adaptivity or learning evidence | `references/assessment.md` |
| Scientific model, experiment or role-play | `references/simulations.md` |
| AI service in the finished app | `references/runtime-ai.md` |
| Model, reasoning effort, speed or client adaptation | `references/model-profiles.md` |
| Creator choices and decision continuity | `references/design-dialogue.md` |
| Representations, multimedia and attention | `references/cognitive-ux.md` |
| Review scheduling and difficulty selection | `references/adaptive-practice.md` |
| Game mechanics, motivation and transfer | `references/learning-games.md` |

Do not load every reference automatically in native mode. An offline quiz can provide feedback and hints without runtime AI. A teacher demonstration may need discussion prompts rather than individual records. Use one or several perspectives according to the task, without automatically launching multiple agents.

## Sources and language editions

The standalone files are generated from each edition’s `SKILL.md` and references. Use the finished files as distributed; the maintainer’s local generator is not included in the public checkout or required for use.

English and Czech are installable editions. The six other languages use the English skill with localised guides. See [migration](MIGRATION.md) for v1.6.2. The [Czech edition](../cs/README.md) adds conditional guidance for Czech schools. Do not copy Czech curriculum requirements into the international edition.

## Review a result

Check the intended learner action and evidence, subject correctness, feedback, help, accessibility and operating constraints relevant to your app. Distinguish technical behavior, didactic suitability and actual learning outcomes. State what was checked and what remains unknown.

The published [eight-task model evaluation protocol](MODEL-EVALUATION.md) provides comparable tasks and evaluator criteria. Keep those criteria out of the tested model's input. The suite is prepared, not executed; earlier exploratory runs do not establish cross-provider reliability. Report only evaluations actually run, separating initial outputs from repairs.

Choose by task complexity before a model name. If a meaningful criterion still fails after a focused repair, follow the escalation and stopping rules in the model reference. Missing sources or tools are not repaired by raising effort. Standard serving speed is the starting point; paid acceleration is a separate authorized choice.

The Russian package is `ru/` (ID `metodiki-obucheniya`); the Spanish package is `es/` (ID `metodologias-de-aprendizaje`). Use `--edition ru` or `--edition es` for a single export. Choose the relevant language rather than loading parallel translations together. Translation is not country-specific curriculum adaptation.
