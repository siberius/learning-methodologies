# Evidence, assessment and feedback

## Check that a hint leaves work for the learner

If a hint should lead to another learner attempt, point to a principle or an input to examine. Leave the key inference to the learner. Review the hint together with the task, answer choices, visuals and earlier hints in the order the learner sees them. If this combination lets the learner copy the result or the deciding step without using the target skill, treat it as explanation or solution reveal. Offer that separately in practice and mark supported work when relevant. Only require an unseen case when independent performance is actually being assessed. Let the teacher set support to suit the goal; access accommodations are not automatically content hints.

## Start with the decision

For each important learning goal, specify the learner's action, evidence collected, success criteria and the next instructional decision. Include conditions such as access to hints, reference material, collaboration and time limits. Set practical or social criteria where those are the intended outcomes, rather than substituting a recall quiz.

Example: given an unfamiliar circuit, the learner predicts the effect of a change and explains why. Evidence includes the prediction and causal explanation. A rubric checks the relevant principle, application and reasoning. A misconception triggers a contrasting example and another independent attempt.

## Keep purposes explicit

In practice mode, learners may request explanations, retry and use graduated support. Record support use separately from independent success. Feedback should name what is correct, identify the relevant gap and give an actionable next step followed by an opportunity to revise or apply it.

In an assessment mode, define permitted assistance and scoring before the attempt. Keep tutoring assistance consistent with those conditions. Explain whether feedback is immediate or deferred and why. Do not silently transfer practice scores into consequential grades. Formative assessment uses evidence to adjust learning; summative assessment reports achievement against defined criteria. A score without a subsequent decision does not itself constitute formative assessment.

## Choice, independence and reasoning

When a task requires a choice and an explanation, report and evaluate **choice correctness**, **independence on this case**, and **reasoning review status** separately. For example: “Correct choice · unassisted attempt · explanation pending review.” An unassisted attempt can be wrong. Record hints and corrections against the practice case; a genuinely unseen check without content assistance can be unassisted even if the learner used a hint earlier in practice.

A missing required explanation makes a submission incomplete. A substantively wrong explanation can still be complete. Without a validated way to assess free text, mark the explanation as pending review and do not award reasoning points automatically. Length, matching keywords, and a correct choice do not establish sound reasoning. Score a structured link between observation and conclusion only if it fits the learning goal and accepts valid alternatives. A correct match is not evidence that the learner can explain it unaided in their own words.

Test a wrong practice attempt followed by a hint and a correction. On the new case, try a correct choice with both a contradictory explanation and a valid paraphrase. In practice, feedback on an error should enable a next step. If the first complete submission is used as evidence, preserve its record. Label review or correction separately.

## Hand off results when needed

If a teacher needs to see a response or explanation, agree on when and where. For immediate review, a legible result in the current tab is enough; say if reset or closing the page clears it. For later review, use the simplest agreed path (for example, local print or download without automatic sharing). Before resetting a result that has not been handed off, offer to keep it or explicitly discard it. A download is not confirmation that the teacher received the result. Starting a download does not prove that the file exists. If later handoff matters, let the learner verify that the file is available before clearing the result, or explicitly discard it.

Include the case ID, first choice or performance, independence status, and explanation if needed. A later attempt must not replace the first-attempt evidence. Keep teacher keys out; do not add names, accounts or storage without need and approval. On a shared device, do not expose a previous learner's free text after it has been discarded or a new group starts. If several cases are open, check the handoff by reopening each old case, not just the one visible at reset. Keep the record of which cases were shown separate, within the agreed scope; clearing answers during a device handoff must not by itself make a previously shown case count as new.

## Design trustworthy tasks

When the application measures first independent performance, check the actual interface for answers leaked in placeholders, examples, headings or later tasks shown early. Revising a submitted check must not rewrite the first-attempt status. Returning to or reloading the same case is practice, not new independent evidence. If the application does not know whether the learner already used a hint or saw the solution for that case, do not label the attempt “without help”, even in practice. Mark independence as unverified or offer a case whose novelty you can establish. In a scored interface that relies on stored history, test both a failed read and a failed write; neither may make an old case appear new. Do not retain answer text merely to track help.

Check the answer key, explanation and plausible alternatives. For multiple-choice tasks, prefer meaningful distractors linked to known errors and avoid accidental clues. For open responses, accept equivalent wording, valid alternative methods and stated assumptions. Do not make one model answer the only correct formulation.

Use a short rubric with observable criteria, performance descriptions and examples, including borderline and alternative correct responses. Keep dimensions separate when useful: factual accuracy, reasoning, procedure, communication or collaboration. Penalize language mechanics only when they belong to the goal. Speed and public rank need an explicit educational purpose; participation points, badges and completion certificates do not demonstrate mastery.

When implementing a task bank, make the relevant decisions explicit in its existing data format. Useful fields may include a stable task ID, goal ID, prompt, accepted answers or rubric, explanation, hints, source and review state. Add numeric units and tolerances where needed. Keep response records separate: answer, assistance used, attempt and evaluation state. This is an example, not a required schema; a small shared demonstration does not need tracking.

## Limits of AI judgment

Treat an AI score or error classification as a provisional judgment. Validate against teacher-reviewed examples and domain checks where available. When evidence is ambiguous, request clarification or mark it for review; do not manufacture certainty or use an uncalibrated confidence number as proof. Give learners a way to challenge feedback and give teachers an override with the original response and scoring rationale visible. Consequential decisions require an accountable human review process that fits the setting.

## Evaluate the learning claim

Where feasible, compare an initial task with a comparable independent task after instruction, then sample retention after a delay and transfer to a different context. Interpret improvement cautiously: repeated items, hints and unequal starting conditions can change scores. A small classroom pilot can identify problems but does not by itself establish causal efficacy.

Track completion, usage, time, enjoyment, latency and errors as operational or experience indicators. Keep them separate from learning outcomes. Choose the least data needed for the instructional decision, and state what the evidence cannot establish.

## Debugging incorrect grading

Separate the observed behavior, expected result and proposed cause. Treat the cause as a hypothesis: reproduce the failure and try a case that could refute it. If a quiz rejects `0,5`, also try `0.5` and inspect the value and rule actually used in comparison. Do not change the answer key or normalize formats globally without confirming the cause and the task requirements. After a targeted fix, recheck previously accepted and genuinely incorrect answers. If the code or state cannot be inspected, mark the cause as unconfirmed. [Wu et al., XYEval (2026, preprint)](https://arxiv.org/abs/2609.23939) studied agents given misleading advice, not student learning.

## Sources

- [Wisniewski, Zierer and Hattie, 2020](https://doi.org/10.3389/fpsyg.2019.03087): feedback effects vary with the information provided. Design an actionable next step and a chance to revise; do not mandate immediate feedback across tasks.
- [Andrade, 2019](https://doi.org/10.3389/feduc.2019.00087): formative self-assessment uses criteria to guide revision. Let learners act on what they notice rather than just award themselves a mark.
- [Double, McGrane and Hopfenbeck, 2020](https://doi.org/10.1007/s10648-019-09510-3): the meta-analysis supports formative peer assessment. Specify criteria and how comments will be used without treating one activity format as universally best.

- [EEF, Teacher Feedback to Improve Pupil Learning](https://educationendowmentfoundation.org.uk/education-evidence/guidance-reports/feedback): learning intentions, evidence of gaps, purposeful timing and opportunities to act on feedback. This teacher-feedback guidance does not validate every AI feedback implementation.
- [IES practice guide](https://ies.ed.gov/ncee/wwc/PracticeGuide/1): independent retrieval and delayed review inform the proposed evaluation approach.

The workflow, example rubric and implementation choices above are design recommendations. Their suitability must be checked against the learners, subject, stakes and available evidence.

## Check decisions and repair consequences

For a single-answer item, solve the actual prompt independently and try to defend every option under its stated units, precision and assumptions. Exactly one must remain defensible. For multiple-answer items use the declared answer rule; for open tasks retain valid alternatives. Then apply each claimed erroneous procedure to the actual item data: it must produce the intended distractor. Recheck affected options after changing the prompt. Equivalent fractions or unstated rounding must not create a second correct answer.

Map observed response to possible explanation, a distinguishing follow-up and a concrete next action. One wrong answer does not diagnose its cause. In evidence-centered design, identify the target competence, observable evidence and task that elicits it. Game events may have alternative explanations such as motor difficulty, exploration or guessing; telemetry alone does not establish persistence or personality. Explain necessary data collection.

If the content, answer key or tutor explanation is wrong, acknowledge and correct it, then inspect dependent hints, tasks, scores and progress. Do not treat an affected attempt as evidence of learner ignorance. Preserve the needed original evidence and content version; mark uncertainty and offer a fresh check where necessary. Teacher and learner views must use the same version of prompts and choices.

These verification procedures are adapted as design principles from [Learning Commons' check-for-understanding resources](https://github.com/learning-commons-org/agent-skills/tree/main/skills/k12-check-for-understanding). They do not import its fixed formats, US curriculum defaults or source-attribution restrictions.
