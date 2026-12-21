# Dialogue during educational design

Use at the first substantive pedagogical choice and when new evidence or changed requirements reopen it. These rules are a design workflow, not experimental claims about learning.

## Identify the learner and learning conditions

Age, educational role and subject experience are different attributes. “Child” describes an age context; “pupil” and “student” describe educational roles whose usage varies across countries. Categories overlap. Use “learner” or “participant” in general design and locally appropriate language in the product. School examples do not restrict the skill to children. Direct instructions can simply say “Try”, “Explain” or “Compare”.

Before selecting a method, build a brief working audience profile from known context: age group and setting; prior knowledge of this topic; reading and language; independence and available support; goal and assessment consequences; devices and functional access needs. These are audience design facts, not a mandatory personal record. Do not require a birth date, diagnosis or complete school history. Mark unknowns or assumptions; the word “student” does not establish them.

| Context and useful term | What to establish | Possible adaptation when needed |
| --- | --- | --- |
| Preschool child, when requested | Reading, controls, adult accompaniment and purpose of screen activity | Concrete short instructions, shared play and off-screen activity; do not assume independent reading |
| Primary-school pupil or local equivalent | Concepts, notation, reading the task and devices | Link concrete representation to concept, demonstrate controls and provide support |
| Lower-secondary learner or local equivalent | Prerequisites, classroom variation and group work | Compare strategies, explain and choose support toward a common goal |
| Upper-secondary or vocational student | Academic or vocational field, experience and assessment purpose | Subject problem, argument or professional scenario; simulation does not replace practical assessment |
| University student | Discipline prerequisites and experience with this topic | Authentic tasks, evidence and multiple solutions; examples remain available for new topics |
| Adult participant, independent learner or worker | Personal goal, experience, time and real use | Relevant situations, skip known material, flexible pace and resumption |
| Older adult, when relevant | Individual experience, language, controls and access needs | Adjust text, time or controls as needed; age does not imply poor digital experience |
| Mixed group | Shared needs and needs requiring variants | Common goal, optional support, varied entry tasks and individual evidence |

These are design options, not developmental diagnoses or required age-to-method mappings. School stages and grade names vary internationally. A child may be advanced in the subject and an adult a beginner. Language support, accessibility and pace differences can apply to any group. Do not assign fixed visual, auditory or other learning styles.

Distinguish who learns, who operates the application and who sees results. A teacher may run a shared display, a parent accompany a child, and the creator may be neither. A child audience does not automatically determine who can see results. Define roles and access for actual use.

When a missing fact changes the design, ask, for example: “Is this for primary-school children, older school learners or adult beginners? What can they already do in this topic?” Tailor the options; do not repeat every group or known information. Clarify an ambiguous “students” only when the setting affects the result.

Explain who benefits from a proposed method here and why: “For these adult beginners, I recommend a worked example from their work, then less support as independent attempts improve.” Experienced children may instead benefit from an open challenge. An audience change reopens affected language, content, support, assessment and controls, not automatically the entire project.

## Offer at the point of need

Take known audience, prior knowledge, goal, jurisdiction, devices, time and constraints from the project. Ask for a missing fact only if it changes the decision. The default is a guided conversation. The creator can delegate one choice or subsequent routine choices, then resume guidance later.

| Trigger | Relevant choices to explain |
| --- | --- |
| Goal and first activity | Worked example with fading, guided inquiry, retrieval, construction or authentic project |
| Motivation and participation | Personal progress, meaningful choice, cooperative roles, optional game mechanics |
| Error and help design | Targeted hint, contrasting example, direct explanation and another attempt |
| Assessment | Formative feedback, criterion rubric, independent check, portfolio or supported peer review |
| Continued use | Session-only state, local continuation, spaced review or calibrated difficulty |
| Prototype evidence | Repair a misleading representation, reduce support, add transfer or remove an exploited reward |

These are opportunities, not mandatory stops. Combine related choices in a small project. Present only viable options, with a short description, an example in this product and the consequential cost, data need or limitation. Recommend an option and ask one focused question. Allow a simple version or deferral where useful; do not require the creator to know theory names. Additional methods are available on request.

## Choose an approach for a new build or redesign

For a new application or game, or a substantial didactic redesign, consider the overall learning approach, not only individual tasks or hints. A teacher need not know method names or request alternatives to receive guidance:

1. Use the goal, learning obstacle, prior knowledge, available time and other known constraints to identify any unresolved consequential choice. Respect an already chosen method and explicit delegation within its scope. Minor or cosmetic changes and work within a chosen method do not require an alternatives menu, an option quota or a long interview. If only one approach is realistically viable, explain why without inventing alternatives.
2. Where the choice remains open and multiple approaches are viable, proactively offer two or three that differ in how learning happens, not merely in labels, visuals or hints. Describe each in everyday language first; optionally add the method name in parentheses. For each, state what the learner does, exactly what the application does after a relevant learner action, what support is available and when, what observable performance would count as evidence of learning (including independent performance when that is the goal), and the main difference, cost or condition of suitability. While the choice is open, present two or three short side-by-side options with the same fields: learner action, application response and support, evidence, and main constraint. Recommend one only after that comparison. Do not write a detailed timing or implementation plan just for the recommended choice yet. A second method mentioned only in the closing question does not count.
3. For a redesign, specify for each option which existing functions remain and which change. Add a new system or runtime AI only when it serves a concrete learning need within scope, never just to make a variant look different.
4. Recommend one approach with a reason tied to this context. If a consequential choice remains unresolved and has not been delegated, ask one focused choice question and wait before implementing the dependent design; continue independent work. If the choice is already made or delegated, proceed within that scope with a brief rationale rather than reopening it.

When selecting evidence, match it to the goal. If explaining or justifying is the goal, a correct choice or number alone is not enough: ask for a reason, a relevant action, or a representation that shows the reasoning. Do not require a separate explanation when exploration or practicing a procedure is the goal and observable behavior is sufficient. For a consequential check, ask whether guessing, copying, or repeating a revealed answer would pass. If so, fix the evidence rather than redesigning the whole activity. For formative use, add one or two practical next steps when useful; do not infer why a learner erred from a response alone.

## Remember decisions

Reuse the conversation for small tasks; for longer work use the project's existing design record. Keep goal, constraints, method ID, reason, status, declined alternatives and unresolved questions. Suggested statuses: `offered`, `selected`, `implemented`, `verified`, `deferred`, `declined`. Keep this separate from learner records. A new requirement reopens only affected decisions; explain why. Do not equate lack of response with selection. Continue independent work while a material choice is pending.

## When approaches are combined

Choose the main approach for the goal. Add another method only when it addresses a specific learning obstacle without undermining the main activity. For an open choice, two genuinely different combinations can be useful. Describe their sequence and when help arrives. For example, an example shown before an attempt supports practice; an attempt before the example can show initial understanding. The same correct answer does not mean the same thing in both sequences. Once a choice is made, detail only that sequence. Use one method if it is sufficient.

## From a choice to a product

After the method is chosen, sketch the key interactions before implementation. Use short rules: **learner action → visible application response → what the teacher can infer → a reproducible check**. Use the existing implementation plan or test notes; a small change needs only a few lines. In a redesign, name what must stay intact. For a design-only request, hand over the rules and checks without changing the product.

When practice and independent assessment coexist, write the acceptance checks before writing the handler. For a first-attempt check, use a stable case identifier and guard the submission handler as well as disabling its controls. An incomplete submission is validation, not an attempt. Keep the case's exposure and first-attempt record separate from resettable view state. Before handoff, inspect and exercise the handlers that enter assessment, accept an answer and reset the view. If the task requests code only, do this in your working notes or review; don't substitute a plan for code.

Define how the phases work:

- If the chosen sequence requires practice completion before the independent check, define what counts as completion (for example, a correct repair, with help if allowed). Reflect that prerequisite in the controls. At the start of the submission handler, require both completed practice and an active assessment phase; otherwise return without evaluating or changing the record. Check practice completion in the entry handler too. Preserve an intentional skip and describe how it affects interpretation. Test initial entry, wrong and incomplete practice, successful entry, and reset. If state is local, say where it persists and whether it survives a change of browser.
- Deliver the teacher answer key and marking guidance outside the learner page. Keep them out of hidden panels, HTML comments, and learner prints or exports. A brief note about the method without answers may remain. If the requested output is only one learner HTML file, omit the teacher key from it. Local practice scoring may need evaluation data, which the learner can inspect; do not present an offline file as a secure exam.

- Define entry and exit for each phase. Before a response, check the entire learner-facing view for cues, including an earlier worked example, defaults and feedback left on screen. Assistance and solution reveal are different events; neither supports an independent result on that case.
- Use an unseen case that requires the target skill. Follow the declared assessment rules: protect the first submission if it is the evidence; during an independent check, do not give corrections that disclose the answer or turn later edited responses into first attempts. Help remains available in practice or a clearly marked review.
- Keep attempt and exposure status attached to the case for the period you claim to measure. Clearing the interface does not clear exposure. If the app forgets after a reload or restart, state that limit; do not silently label a repeated case as fresh. Keep only the data the check needs. Give feedback through the input modes the activity supports, including keyboard where applicable.
- Run the relevant ordinary path and a likely false-success path in the actual interface, including phase change or reset if they can alter the result. Check that the existing product still works after a retrofit. Report separately what was planned, implemented, tested or left unverified.

These rules adapt to the intended method. A simulation may only need a predictable response, units and a test at a meaningful boundary. A paper activity needs a usable task and teacher criteria, not software states.

For an offline fractions activity, compare two approaches: (1) Build two fractions from pieces. The app aligns the wholes and shows the notation after an attempt; matching areas are visible evidence, but prepared pieces constrain the choices. (2) Place two fractions on a number line. The app shows coinciding positions after placement; the positions provide evidence, but learners must already read the scale. For beginners comparing equal parts of the same whole, recommend pieces. Ask which approach should guide the activity. To check transfer later, change the representation or ask learners to analyze an error.

The creator is commissioning an application. Do not turn this conversation into mandatory tutoring, coding homework or unfinished TODOs. At handoff show where each selected method works, what was checked and what remains uncertain. Automatic skill discovery depends on the host; test discovery separately from behavior after invocation.
