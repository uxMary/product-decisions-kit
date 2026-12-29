# Task-based workflow review

Use the checks relevant to the specified task. These are original review questions informed by [Jakob Nielsen's usability heuristics](https://www.nngroup.com/articles/ten-usability-heuristics/) and [WCAG 2.2](https://www.w3.org/TR/WCAG22/). They do not replace those sources, participant research or a complete accessibility audit.

| Check | Ask | Evidence to request |
|---|---|---|
| Goal and language | Can this actor recognise the next useful action and its meaning? | Task attempt, labels, domain vocabulary |
| State and truth | Is the displayed status consistent with the authoritative result? | State model and response contract |
| Context and freshness | Are scope, selected records, time range and stale data clear? | Data provenance and refresh behaviour |
| Roles and boundaries | Can different roles understand what is unavailable and why? | Permission rules and role-specific tests |
| Control and consequence | Can people inspect material details before a costly action? | Action scope and review step |
| Interruption and recovery | What survives a timeout, lost connection or return visit? | Persistence, idempotency and recovery contract |
| Consistency and reuse | Is the pattern aligned with similar tasks, including justified differences? | Pattern guidance and comparable flows |
| Access and input | Is there an alternative to drag/hover, with meaningful focus and errors? | Keyboard and assistive-technology checks |
| Scale and environment | What changes with large data, small screens, slow networks or offline use? | Representative contexts and stress cases |
| End-to-end completion | Does the user know the result and the next action, including help? | Outcome verification and support hand-off |

Use findings with: task/state, evidence, affected actor, consequence, proposal and verification. Label severity as provisional when occurrence or exposure is unknown. Record not-tested separately from not-applicable. Do not average check marks into an invented usability score.

For focused follow-up, use the [inclusive UX reviewer](../skills/review-inclusive-ux/SKILL.md) or [microinteraction reviewer](../skills/review-microinteractions/SKILL.md). The [reviewer guide](../principles/README.md) explains evidence limits and credited sources.
