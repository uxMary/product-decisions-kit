# review-microinteractions: original review questions

Choose relevant checks. These are original prompts with source attribution, not copied vendor checklists.

## MIC-01: Purpose and no-motion baseline

Name the task benefit. Compare keeping, simplifying or removing the effect; no added animation may be the best recommendation.

Source IDs: apple-motion, material-motion, nng-motion-purpose.

## MIC-02: Trigger, rules and states

Specify the trigger, conditions, affected scope, state transition and repeat behaviour. Distinguish hover, keyboard, touch and programmatic changes.

Source IDs: apple-motion, wcag22.

## MIC-03: Truthful feedback

Does feedback reflect the authoritative result? Do not show success from an animation ending or invent a progress percentage for an unmeasured process.

Source IDs: wcag-status, nng-heuristics.

## MIC-04: Latency and optimistic changes

Give meaningful immediate acknowledgement without confusing it with completion. Optimistic changes need a known reconciliation/recovery contract.

Source IDs: apple-motion.

## MIC-05: Timing and platform fit

Use existing platform/system tokens where available. Any proposed timing is a design hypothesis, not a universal millisecond rule.

Source IDs: material-motion, apple-motion, nng-motion-execution.

## MIC-06: Interruption and cancellation

Can the person continue or interrupt a transition? Stopping an animation is different from cancelling an already-started external operation.

Source IDs: apple-motion.

## MIC-07: Reduced motion and stable alternatives

Describe a reduced-motion or no-motion version that preserves state and task information. Inspect the preference response; do not assume a CSS declaration covers every component.

Source IDs: wcag-motion, apple-motion, material-motion.

## MIC-08: Input and gesture alternatives

Do not make feedback hover-only or operation drag-only. Check keyboard and a suitable simple-pointer alternative independently.

Source IDs: wcag-drag, wcag22.

## MIC-09: Focus and announcements

Keep focus intentional and announce material status when appropriate. Do not move focus merely to announce a toast or announce every keystroke.

Source IDs: wcag-status, wcag-focus.

## MIC-10: Frequency and attention

Repeated decorative loops, peripheral movement and cursor followers may compete with the task. Check actual interference and offer a calmer baseline.

Source IDs: apple-motion, wcag-pause, nng-motion-purpose, nng-motion-execution.

## MIC-11: Automatic motion and flashing

Identify the applicable criterion and its conditions before reporting a failure. Do not create flashing demonstrations or label every spinner a violation.

Source IDs: wcag-pause, wcag22.

## MIC-12: Performance and execution truth

Consider low-powered devices, frame stability, battery and rapid repeated input. A smooth visual effect is not evidence of a successful backend action.

Source IDs: apple-motion.

## MIC-13: Recovery and limits of undo

Specify what can really be reversed, how long recovery is available if known, and how an uncertain external result is reconciled before retry.

Source IDs: wcag-status, apple-motion.
