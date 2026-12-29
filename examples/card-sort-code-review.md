# Card Sort Kit: an evidence-scoped code review

**Scope:** read-only source inspection of [the pinned public commit](https://github.com/uxMary/card-sort-kit/tree/4832a0e167d46d9d283037e57295b9ce613d0a64). This review did not change Card Sort Kit or run a new live accessibility test.

The authoring assistant inspected the local source corresponding to that commit. The following observations are deliberately limited to what code can establish.

## Inspected evidence

- [CODE-MOVE](https://github.com/uxMary/card-sort-kit/blob/4832a0e167d46d9d283037e57295b9ce613d0a64/src/app.js#L99): Source inspection found a labelled Move to select and a change handler that moves the card and restores focus to that select. This does not establish runtime input or assistive behaviour.
- [CODE-MOTION](https://github.com/uxMary/card-sort-kit/blob/4832a0e167d46d9d283037e57295b9ce613d0a64/styles.css#L6): The inspected stylesheet declares button/card colour and border transitions inside a prefers-reduced-motion: no-preference query. This is a code-scoped observation, not a test of every component or user preference path.
- [CODE-STATUS](https://github.com/uxMary/card-sort-kit/blob/4832a0e167d46d9d283037e57295b9ce613d0a64/index.html#L16): The document contains a polite status region and the move handler updates its text. No screen reader was run in this review.

## Review inclusive UX

**Task and people:** Place a card into a group, including people who do not use precise dragging. No participant research was supplied.

**Scope and evidence:** Read-only inspection of the pinned public source: app.js card markup/move handler, index.html status region and styles.css preference guard. No fresh live keyboard, pointer or assistive-technology test was run.

**Exclusion risks:** The code has an alternate control path. Runtime keyboard operation, single-pointer non-drag operation, focus visibility, target geometry and announcement quality still need checking.

**Proposed changes:** Retain the labelled alternate operation and avoid declaring the complete dragging criterion satisfied from source inspection alone. Verify the task under each relevant input path before changing the pattern.

**Coverage and unknowns:** Observed source provisions are separated from untested user-facing behaviour. No conformance or inclusive-outcome claim follows.

**Participation and verification plan:** Exercise an actual study with keyboard and non-drag pointer input separately; inspect screen-reader announcements, zoom/focus and relevant participant understanding.

### Check interpretation

| Check | Status | Limit and next test |
|---|---|---|
| INC-03 | observed-working | Code-scoped observation only: a labelled alternative and handler exist. This is not a passed keyboard, pointer or WCAG task test. Run both actual input paths separately and inspect usability and all applicable exceptions. |
| INC-04 | not-tested | No runtime focus visibility or overlay behaviour was inspected. Check focus at relevant viewport and zoom. |
| INC-13 | not-tested | A declared status region does not prove the right announcement occurs in an assistive-technology experience. Test material status updates with the relevant assistive technology and task. |

## Review microinteractions

**Purpose and baseline:** The task can be understood through stable card placement and explicit feedback. Additional movement is not justified by this inspection.

**Trigger rules and states:** Source shows the move command updates placement, restores focus to the same select and writes a status message. No complete runtime state sequence was measured here.

**Feedback and truth:** The code updates the status region after the local placement change. That is not evidence of a remote collection or service outcome.

**Normal and reduced motion:** The inspected colour/border transition rule is conditional on no-preference. Retain the stable fallback; test actual settings and any other components before claiming general support.

**Interruption and recovery:** Check rapid moves, selecting a different group and return focus in a live task. The inspected cosmetic transitions should not be treated as an execution gate.

**Platform fit and verification:** Use the existing quiet pattern. The declared duration is an implementation choice, not a universal guideline. Verify runtime preference response, focus and announcements before suggesting extra motion.

### Check interpretation

| Check | Status | Limit and next test |
|---|---|---|
| MIC-07 | observed-working | Code-scoped observation: the inspected cosmetic transition is gated by the preference query. This is not a claim about all motion or runtime behaviour. Exercise both settings and inspect other components and state feedback. |
| MIC-09 | not-tested | The markup and text update exist, but announcement and focus experience were not tested. Exercise the task with keyboard and appropriate assistive technology. |
| MIC-12 | not-tested | No performance, frame, device or service measurements were made. Measure only if performance is relevant, on a representative device and task. |

## Recommendation

Keep the useful existing provisions and perform the missing task tests. This inspection does not justify adding decorative animation or presenting the app as accessibility-certified. See the [reviewer guide](../principles/README.md).
