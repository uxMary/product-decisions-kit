# Fictional card-sorting task: alternatives to dragging

**Fictional exercise.** These are proposed reviews of a supplied brief, not findings about a live product.

Review a fictional sorting board described in a brief: cards move by dragging or a labelled Move to control. There is no live implementation or user study supplied.

## Review inclusive UX

**Task and people:** Group task cards. Consider people using keyboard, touch without precise dragging, assistive technology or a temporary hand restriction; do not treat those experiences as interchangeable.

**Scope and evidence:** Only the synthetic brief is available. No implemented controls, focus sequence, accessibility tree, CSS geometry or participant task was inspected.

**Exclusion risks:** A Move to control may offer the right operation, but its existence does not establish keyboard operation, a usable non-drag pointer path or meaningful announcements.

**Proposed changes:** Preserve the labelled alternative, then inspect its actual input paths. Keep the card’s identity and destination understandable without relying on the movement animation.

**Coverage and unknowns:** Input alternatives, target size, focus, status and participant comprehension need direct verification. A broad accessibility pass is unavailable.

**Participation and verification plan:** Try the complete task with relevant input methods and invite people with lived experience. Verify the keyboard path and non-drag pointer path separately; inspect announcements and measured target geometry.

### Scoped coverage

| Check | Status | Evidence limit |
|---|---|---|
| INC-03 | risk-to-test | The supplied brief makes this concern relevant, but does not establish implemented behaviour. |
| INC-04 | not-tested | No relevant direct evidence was supplied for this check. |
| INC-07 | not-tested | No relevant direct evidence was supplied for this check. |
| INC-13 | not-tested | No relevant direct evidence was supplied for this check. |

## Review microinteractions

**Purpose and baseline:** The task is moving a card, not watching a transition. A static placement change with clear confirmation is a valid baseline.

**Trigger rules and states:** On a valid move command, update the indicated destination; handle repeated commands and an invalid target without losing the card. The brief does not establish implemented behaviour.

**Feedback and truth:** Confirm the specific card and destination after the actual state changes. Do not announce completion merely because a visual transition finishes.

**Normal and reduced motion:** Propose subtle continuity only if useful, with a stable no-motion update preserving the same label and result information. Inspect the actual preference behaviour before claiming support.

**Interruption and recovery:** Allow the person to continue without waiting for cosmetic motion. Check focus after the move and a path to change the placement again.

**Platform fit and verification:** Use the existing component system. Test keyboard, single-pointer alternative, rapid repeated moves, announcement relevance and reduced-motion preference; no universal duration is prescribed.

### Scoped coverage

| Check | Status | Evidence limit |
|---|---|---|
| MIC-01 | risk-to-test | The supplied brief makes this concern relevant, but does not establish implemented behaviour. |
| MIC-07 | not-tested | No relevant direct evidence was supplied for this check. |
| MIC-08 | not-tested | No relevant direct evidence was supplied for this check. |
| MIC-09 | not-tested | No relevant direct evidence was supplied for this check. |

## Next step

Use an actual permitted prototype and relevant participant input. The [reviewer guide](../principles/README.md) explains which source types and evidence support each claim. No score, source endorsement or implementation pass is implied.
