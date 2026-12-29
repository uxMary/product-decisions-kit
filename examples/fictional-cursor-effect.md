# Fictional cursor follower: when removing motion may help

**Fictional exercise.** These are proposed reviews of a supplied brief, not findings about a live product.

A fictional website brief proposes a continuously moving shape following the pointer as a brand detail. Review it without a recording, code or task data.

## Review inclusive UX

**Task and people:** Read the page and choose a navigation action. Consider pointer visibility, motion sensitivity, attention, touch use and keyboard use without assuming one pattern fits everyone.

**Scope and evidence:** A textual proposal is available. There is no evidence that the effect obscures content, harms performance or has actually caused difficulty.

**Exclusion risks:** A decorative follower could compete with focus or obscure a control; treat that as a risk to test, not proof that cursor effects are always bad.

**Proposed changes:** Compare the standard pointer with a simplified optional effect. Keep the normal pointer and control states understandable and preserve the full task without the effect.

**Coverage and unknowns:** Actual overlap, preference response, hit testing, keyboard focus, touch behaviour, performance and participant reactions are unknown.

**Participation and verification plan:** Inspect a prototype with representative input methods and motion settings, then discuss actual task interference with relevant participants. Do not simulate a disability as research evidence.

### Scoped coverage

| Check | Status | Evidence limit |
|---|---|---|
| INC-01 | not-tested | No relevant direct evidence was supplied for this check. |
| INC-04 | not-tested | No relevant direct evidence was supplied for this check. |
| INC-16 | risk-to-test | The supplied brief makes this concern relevant, but does not establish implemented behaviour. |

## Review microinteractions

**Purpose and baseline:** The proposed benefit is brand expression, not a demonstrated task need. Recommend comparing it with a standard-pointer, no-effect baseline; removal is a legitimate outcome.

**Trigger rules and states:** Define entry, movement, idle, exit, touch and keyboard behaviour before proposing more effects. Do not create a fake cursor or hide the normal pointer as an unreviewed assumption.

**Feedback and truth:** Keep hover, focus and activation feedback attached to the actual controls. The follower must not imply that an action has been selected or completed.

**Normal and reduced motion:** If retained, limit the effect to a meaningful, optional scope and provide a stable no-effect version when reduced motion is requested. A fade is not mandatory.

**Interruption and recovery:** The effect must not capture pointer input, delay actions or obscure controls. Its absence should leave the same usable page and standard pointer.

**Platform fit and verification:** Test actual overlap, frequent use, touch absence, keyboard focus, reduced motion and performance on a representative lower-powered device. Classify automatic versus interaction-triggered motion before applying a criterion.

### Scoped coverage

| Check | Status | Evidence limit |
|---|---|---|
| MIC-01 | risk-to-test | The supplied brief makes this concern relevant, but does not establish implemented behaviour. |
| MIC-05 | not-tested | No relevant direct evidence was supplied for this check. |
| MIC-07 | not-tested | No relevant direct evidence was supplied for this check. |
| MIC-10 | risk-to-test | The supplied brief makes this concern relevant, but does not establish implemented behaviour. |
| MIC-11 | not-tested | No relevant direct evidence was supplied for this check. |
| MIC-12 | not-tested | No relevant direct evidence was supplied for this check. |

## Next step

Use an actual permitted prototype and relevant participant input. The [reviewer guide](../principles/README.md) explains which source types and evidence support each claim. No score, source endorsement or implementation pass is implied.
