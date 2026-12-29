# Inclusive UX and microinteraction reviews

Use a source library to ask better questions, not to claim that every principle applies to every product. These two reviewers select checks for a particular task, platform, people and evidence.

| Need | Use | Output |
|---|---|---|
| Understand who might be excluded and what alternatives preserve task value | [Inclusive UX reviewer](../skills/review-inclusive-ux/SKILL.md) | Person-context mismatches, proposals, scoped coverage and a verification plan |
| Explain how a control or transition should respond | [Microinteraction reviewer](../skills/review-microinteractions/SKILL.md) | Trigger/state/feedback specification, reduced/no-motion alternative and recovery cases |

Download either reviewer from the main README, copy its prompt, or use its template without an AI tool. Each skill includes its own questions and attributed source guide; another skill does not have to be installed to use it.

## Choose the evidence before choosing a verdict

| Material available | Useful inspection | What remains unestablished |
|---|---|---|
| Screenshot | Visible content, grouping, apparent affordances and risks | Keyboard, announcements, motion, persistence, exact CSS geometry and often contrast values |
| Recording | Visible sequence and movement | Implemented semantics, alternate input paths, unshown states and user preference support |
| Prototype | The paths and settings actually exercised | Production data, backend outcome and unimplemented cases |
| Code | Declared structure, event paths and styles | Full runtime behaviour, assistive-technology experience and participant understanding |
| Live interaction | The task, roles, devices and settings actually inspected | Untested contexts and general effectiveness |
| Participant evidence | What supplied participants actually experienced | Universal inclusion or population-wide impact without a defensible study |

An observation mode is a limit, not a certificate. For example, code can show a live region is present, but it cannot establish that a screen reader announces the right information at the right time.

## What the source library contains

The [source registry](sources.json) records 16 selected official resources and their access limits. The [check registry](checks.json) maps 29 original review questions to those sources. This is a starting collection, not all UX guidance.

- **Microsoft:** an inclusion method for finding barriers and involving people with relevant lived experience. [Original](https://inclusive.microsoft.design/)
- **Google / web.dev:** educational guidance on context and comparable task experiences. [Original](https://web.dev/learn/accessibility/design-ux)
- **Material Design:** platform transition guidance. Only official indexed excerpts were available in this review because the page body required JavaScript. [Original](https://m3.material.io/styles/motion/transitions/applying-transitions)
- **Apple:** platform guidance on purposeful motion and user control, reviewed through the official Markdown version. [Original](https://developer.apple.com/design/human-interface-guidelines/motion)
- **Nielsen Norman Group:** heuristic and evaluation methods, plus motion purpose and execution. These help identify concerns to investigate; they do not turn an inspection into user research. [Heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/), [evaluation](https://www.nngroup.com/articles/how-to-conduct-a-heuristic-evaluation/), [motion purpose](https://www.nngroup.com/articles/animation-purpose-ux/), [motion execution](https://www.nngroup.com/articles/animation-duration/)
- **W3C:** the WCAG 2.2 Recommendation plus selected informative explanations of input, focus, authentication, status and motion criteria. [Recommendation](https://www.w3.org/TR/WCAG22/)

The kit contains original review prompts and brief source descriptions. It does not redistribute company toolkits, article bodies, paid reports, posters or third-party screenshots. Third-party material and trademarks remain with their owners; none of these organisations endorses this kit.

## Resolve conflicts in context

Establish the task, platform and any applicable requirement first. A normative web criterion has scope, a conformance level and exceptions. A W3C Understanding page explains a criterion but is not itself the normative standard. A platform recommendation may guide an implementation; an inclusion method informs participation; a heuristic identifies a concern to investigate.

Keep those distinctions in the finding. Do not average them into a single score. If brand motion competes with a task or preference, compare a calmer baseline and test the consequence rather than choosing whichever company is most famous.

Important distinctions built into the reviewers include:

- Keyboard operation and a non-drag pointer alternative are separate checks.
- Interaction-triggered non-essential animation and automatic moving/updating content have different criterion scopes; 2.3.3 is AAA, not AA.
- A reduced-motion preference does not mean every effect must fade; preserve meaningful feedback with an appropriate stable alternative.
- No animation can be the correct recommendation.
- A check mark, toast or completed animation is not proof of a service outcome.
- A declared accessible pattern is not a full implementation or conformance pass.

Consult the current original for exact requirements and exceptions rather than relying on an isolated number in a checklist.

## Try the reviewers

1. [Fictional sorting task](../examples/fictional-sort-inputs.md): review input alternatives without inventing a keyboard or screen-reader pass.
2. [Fictional cursor effect](../examples/fictional-cursor-effect.md): compare keeping, simplifying or removing the effect.
3. [Fictional asynchronous save](../examples/fictional-async-feedback.md): distinguish acknowledgement from a confirmed result.
4. [Card Sort Kit code inspection](../examples/card-sort-code-review.md): see what source evidence establishes and what it leaves untested.

The first three are authored exercises, not user studies. The last is a source-code inspection of a pinned public commit, not a fresh live accessibility audit.

## Extend the library carefully

Add a source when it changes a useful decision. Record the original URL, publisher, guidance type, review date and actual access. Write a bounded original review question, explain applicability and what evidence can support it, and add a counterexample where applying it blindly would be wrong. Preserve uncertainty and source ownership. Update the packaged skill copies and run the checks before publishing.
