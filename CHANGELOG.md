# Changelog

## 2.0.0

- Keep the installable English and Czech editions under their existing skill IDs. Six other languages now provide localised guides and use the English edition. Their former packages and installation names remain available at v1.6.2. See [migration](docs/MIGRATION.md).
- Offer genuinely different teaching approaches when the choice is open; preserve the teacher’s decisions and keep paper activities possible.
- Separate a correct choice, the reasons provided by the learner and evidence of an unaided attempt. Keep the first complete result when required; clearing answers on a shared device does not make an already shown task new.
- Verify Czech RVP against its source and require a supplied or explicitly identified ŠVP. The output language does not choose the curriculum.
- Separate static evidence from model responses and browser behaviour. These checks do not establish classroom impact.

## 1.6.2 (2026-12-13)

- Add research notes to the Czech and English assessment, simulation and adaptive-practice references: informative feedback, formative self- and peer assessment, guidance in inquiry, retrieval and spacing. Distinguish design implications from evidence of classroom impact.
- In all eight editions, reproduce incorrect grading and test a competing explanation before changing a quiz key or answer normalization. Cite XYEval as an agent benchmark preprint, not as evidence about student learning.
- Add a manual validation scenario for misleading debugging advice and regenerate affected standalone editions.
- Update all eight install guides to the pinned release tag `v1.6.2`.

## 1.6.1 (2026-11-22)

- Add a static evaluation and benchmark suite:
  - 24 example prompts in `evals/trigger_evals.json`. The keyword heuristic matched all 24 expected scope labels; this did not measure automatic skill loading.
  - A static linter (`scripts/didactic_lint.py`) and unit tests (`tests/test_didactic_lint.py`) for selected patterns, including hard-coded credentials, missing keyboard handling, and ambiguous grading or retry rules.
  - 15 static fixtures in three groups: expected findings, clean inputs and boundary examples. These check linter output, not app behaviour, accessibility or security in use.
  - Automated evaluation runner (`scripts/run_evals.py`) generating machine-readable benchmark reports in `evals/benchmark.json`.
  - Comprehensive documentation in `docs/VALIDATION.md` and `docs/BENCHMARK.md`.

## 1.6.0 (2026-11-20)

- Pin the documented installation to the release tag `v1.6.0` in all eight language editions and remove the CLI temporary-run command from the published guidance; the pinned copy on disk is the state a reader can inspect.
- Add `SECURITY.md` covering content scope, runtime behaviour, verification routes and the current Snyk `W012` report.
- Bump the package version across all eight editions to 1.6.0 and regenerate the standalone editions.

## 1.5.0 (2026-11-14)

- Expand into 8 comprehensive European language editions by adding:
  - German (`de/`): `lernmethoden`
  - French (`fr/`): `methodologies-apprentissage`
  - Polish (`pl/`): `metodyki-nauczania`
  - Ukrainian (`uk/`): `metodyky-navchannya`
- Each new edition contains native `SKILL.md`, `LICENSE`, complete 12 conditional didactic references, `docs/` (`USAGE.md`, `TEACHERS.md`, `MODEL-EVALUATION.md`), `README.md` with Skills CLI installation instructions and canonical author block, and a verified standalone export (`<skill-id>.md`).
- Extended `build_portable.py` and package verification to all 8 editions; all links, anchors, and standalone outputs verified.
- Bumped package version across all editions to 1.5.0.

## 1.4.0 (2026-11-14)

- Clarify age, educational role and topic experience in all editions. Add conditional audience profiles from preschool to adult and mixed groups, functional access needs, creator questions and audience-specific method adaptations.

- Add guided creator decisions with brief method choices, explicit delegation, decision continuity and implementation evidence in EN/CS/ES/RU.
- Add three conditional references per edition: design dialogue, cognitive interface and adaptive practice. Preserve offline scope and optional runtime AI.
- Add twelve stable method cards, differentiated support, transfer and open game design, two-sided item checks, and correction of dependent assessment records.
- Integrate the supplied gamification synthesis and reviewed Claude ecosystem ideas selectively; retain accessibility, source attribution and uncertainty.
- Update usage guidance and regenerate standalone exports. Behavioral checks and package validation are recorded separately; no classroom-effectiveness claim.

## Unreleased: learning games research (2026-11-14)

- Extend all four editions with a conditional reference for learning games and purposeful gamification, including international primary, secondary, university and adult contexts.
- Add a mechanic selection matrix, playable learning sequences, independent learning evidence, accessibility, proportional implementation and validation criteria.
- Distinguish research findings, design frameworks and practitioner experience; include context limits and evidence checked through 2026-11-14.
- Regenerate all four standalone editions from maintained sources. This update does not claim classroom effectiveness or new cross-model behavioral validation.

## Unreleased — AI-slop cleanup (2026-11-11)

- Remove repetitive "proportionate" qualifiers and vague "appropriate/relevant" wording in the English and Czech editions.
- Replace negative contrasts and academic jargon ("documentary claims remain bounded", "algorithmic output", "cognitive offloading", "regulatory action") with plain statements.
- Consolidate repeated model-profile disclaimers into one "What this reference does not claim" section.
- Add a "Write learner-facing text without AI slop" section to the English and Czech `SKILL.md`.
- Align the English and Czech README feature lists and wording with the edited core.
- Regenerate the English and Czech standalone editions; links, anchors, export consistency and license notices pass.
- Spanish and Russian editions keep the 1.3.0 text and were not retranslated.

## 1.3.0 (2026-11-09)

- Integrate the FALR framework (Four-Action Learner Regulation Framework – David Zinger) for learner self‑regulation in a shared cognitive space with AI across metacognition, runtime AI and didactic rationale sections.
- Add a concrete decision example for inserting a cognitive pause before adopting AI suggestions to counter passive cognitive offloading (`references/decision-examples.md`, `cs/references/priklady-rozhodovani.md`).
- Bump package version to 1.3.0 across all language editions (en, cs, ru, es).
- Regenerate standalone files and verify package integrity for all four language editions.

## 1.2.0 (2026-11-05)

- Renumber the current release from 2.4.0 to 1.2.0 at the author’s request; content and MIT licensing are unchanged.
- Explain the didactic rationale for building educational applications with AI, with method‑to‑be‑behavior examples and evidence limits.
- Add complete Russian and Spanish native editions, conditional references, localized documentation and generated standalone files.
- Preserve Czech curriculum extensions separately from the international foundation.
- Extend export and package validation to four editions; preserve the original MIT license in each package.
- Translation and structural review do not establish live provider compatibility or educational effectiveness.

## 1.1.0 (2026-11-04)

Note: Merged entries originally under 2.0.0–2.3.0.

- Added conditional tutor modes, explicit application state, minimal checkpoints and safe‑resume behaviour in both languages.
- Added a short working route and conditional decision examples in both languages.
- Added the Czech `vzdelavaci‑metodiky` edition based on the English 2.1.0 core, with explicit Socratic, Feynman and ZPD guidance.
- Reframed the skill around learning goals, activities, evidence and proportionate implementation or review.
- Updated usage guides, standalone exports and added native `SKILL.md` with installation instructions.
- Initial portable `learning‑methodologies.md` with educational methods, audience and tone guidance, example teaching modes and assessment suggestions.

## 1.0.0 (2026-09-23)

- Initial portable `learning‑methodologies.md` with educational methods, audience and tone guidance, example teaching modes and assessment suggestions.
- Added usage and teacher documentation, overview image and MIT license.
