# Fictional save feedback: separate acknowledgement from outcome

**Fictional exercise.** These are proposed reviews of a supplied brief, not findings about a live product.

A fictional editor animates a check mark after Save is pressed while the remote save can still be pending. Review the proposed states; no service or recording is supplied.

## Review inclusive UX

**Task and people:** Save work and understand whether it is safely retained. Include people who do not see a toast, who need more time, or whose connection is unreliable.

**Scope and evidence:** Only a proposed state sequence is supplied. No service acknowledgement, accessibility implementation or persistence contract is verified.

**Exclusion risks:** A success-looking cue during pending work may create the wrong expectation. A visible message alone does not establish that assistive technology receives it.

**Proposed changes:** Separate request acknowledgement, pending, confirmed save, uncertain result and error. Keep a meaningful recovery path and do not rely on colour, animation or sound alone.

**Coverage and unknowns:** Status announcements, focus behaviour, work retention, reconnection and duplicate handling remain untested.

**Participation and verification plan:** Test delayed and failed saves in an isolated prototype, inspect relevant assistive feedback, and verify how people interpret the outcome before leaving the editor.

### Scoped coverage

| Check | Status | Evidence limit |
|---|---|---|
| INC-11 | risk-to-test | The supplied brief makes this concern relevant, but does not establish implemented behaviour. |
| INC-13 | risk-to-test | The supplied brief makes this concern relevant, but does not establish implemented behaviour. |
| INC-15 | not-tested | No relevant direct evidence was supplied for this check. |

## Review microinteractions

**Purpose and baseline:** Feedback should help the person decide whether they can leave or continue. A clear static status is preferable to a misleading success animation.

**Trigger rules and states:** Save activation → acknowledgement → pending → authoritative success, failure or uncertain outcome. Repeated activation and returning to the page need defined behaviour.

**Feedback and truth:** Use success feedback only after the agreed successful outcome. Do not invent a progress percentage or treat a client timeout as proof that nothing was saved.

**Normal and reduced motion:** Normal and no-motion paths must communicate the same truthful state. Use a stable pending label and suitable final status; any animation remains supplementary.

**Interruption and recovery:** Keep unsaved work where the contract supports it, inspect outcome before retrying an uncertain request, and distinguish cancelling a visual effect from cancelling the save.

**Platform fit and verification:** Agree the result and persistence contract with Engineering. Test rapid input, latency, unknown outcome, failure, focus, reduced-motion behaviour and restrained status announcements.

### Scoped coverage

| Check | Status | Evidence limit |
|---|---|---|
| MIC-03 | risk-to-test | The supplied brief makes this concern relevant, but does not establish implemented behaviour. |
| MIC-04 | risk-to-test | The supplied brief makes this concern relevant, but does not establish implemented behaviour. |
| MIC-06 | not-tested | No relevant direct evidence was supplied for this check. |
| MIC-07 | not-tested | No relevant direct evidence was supplied for this check. |
| MIC-09 | not-tested | No relevant direct evidence was supplied for this check. |
| MIC-13 | risk-to-test | The supplied brief makes this concern relevant, but does not establish implemented behaviour. |

## Next step

Use an actual permitted prototype and relevant participant input. The [reviewer guide](../principles/README.md) explains which source types and evidence support each claim. No score, source endorsement or implementation pass is implied.
