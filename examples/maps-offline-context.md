# Google Maps: worked decision example

**Basis:** public-documentation desk review plus a synthetic request.

**This is not a product audit.** No claim is made that the named product has the proposed issue or that these changes should ship.

## Starting request

Hypothetical request: make an offline journey feel exactly like an online journey.

## People affected

A person planning a drive with limited connectivity; passengers affected by route choices.

Source and factual limits: [Download areas and navigate offline](https://support.google.com/maps/answer/6291838?co=GENIE.PlatformAndroid&hl=en); see the [source register](../validation/sources.md).

## Frame the product problem

**Status:** proposed. These are proposed outputs, not completed product work.

**Request:**
Hypothetical request: make an offline journey feel exactly like an online journey.

**User problem:**
Understand which part of confidence is lost when information is unavailable rather than promising full parity.

**Affected people:**
A person planning a drive with limited connectivity; passengers affected by route choices.

**System context:**
Separate downloaded coverage, connectivity, route availability and freshness of information. The example is Android-documentation based, not a live driving assessment.

**Options:**
- Clarify what is and is not available for the current context.
- Prototype a pre-trip coverage check and an honest degraded state.
- Retain a simple deterministic flow instead of introducing an assistant.

**Smallest test:**
Review a synthetic planning flow at rest with a route inside and outside specified downloaded coverage. Do not test while driving or use anyone’s real location.

**Out of scope:**
No real navigation, current traffic claim, live routing test, location collection or new AI feature.

**Measurement plan:**
Propose testing whether people correctly predict the information available in each context. Baseline and field behaviour remain unknown.

## Review a complex workflow

**Status:** proposed. These are proposed outputs, not completed product work.

**Task scope:**
Hypothetical request: make an offline journey feel exactly like an online journey.

**Actors and states:**
- A person planning a drive with limited connectivity; passengers affected by route choices.
- Online planning → coverage check → connectivity lost → supported offline task / unavailable information → reconnection; freshness can differ from connectivity.

**Risks to inspect:**
Risk to inspect: cached information could be read as live, or a route beyond downloaded coverage could be assumed available. These are test hypotheses.

**Recovery:**
Make the constraint understandable, preserve relevant planning context and expose a safe next step without promising unavailable information.

**Accessibility checks:**
Check readable status cues beyond colour, large targets, screen-reader labels and planning at rest; device use and accessibility have not been audited.

**Coverage:**
Documentation and a hypothetical task only. No live screens, keyboard test, system result or participant behaviour was observed.

**Verification plan:**
- Review a synthetic planning flow at rest with a route inside and outside specified downloaded coverage. Do not test while driving or use anyone’s real location.
- Routing, coverage and freshness signals must be defined by the implementation team before the proposed behaviour can be verified.

## Turn research into shared priorities

**Status:** blocked. These are proposed outputs, not completed product work.

**Evidence inventory:**
No interviews, analytics or customer findings were supplied. Platform documentation (if listed) constrains the exercise; it is not research evidence.

**Opportunities:**
Understand which part of confidence is lost when information is unavailable rather than promising full parity.

**Provisional priorities:**
Propose setting truthful availability expectations before visual parity. Customer research is not supplied.

**Workshop plan:**
Proposed 30-minute decision workshop: pre-read the task and evidence limits; identify the disputed assumption; compare options with Product and Engineering; agree the next small test, an owner and a revisit trigger. The workshop has not occurred.

**Agreements and dissent:**
Possible tension: a visually consistent experience versus an obvious degraded state. Test comprehension of the limitation rather than treating visual sameness as the goal. No actual agreement or dissent has been recorded.

**Ownership:**
Unassigned. Seek the relevant Product, Engineering and Research partners; no named person has committed.

**Revisit trigger:**
Revisit after the small test or an authoritative system contract changes; do not invent a delivery date.

## Review AI actions and user control

**Status:** proposed. These are proposed outputs, not completed product work.

**Ai role:**
Not applicable to this defined offline-state review. A deterministic explanation can address the task; adding an agent is not justified.

**Context and authority:**
No AI delegation or tool execution is in scope. Location permissions and routing correctness need separate product-level verification.

**Proposal approval execution:**
Online planning → coverage check → connectivity lost → supported offline task / unavailable information → reconnection; freshness can differ from connectivity.

**Controls:**
Retain ordinary user control over the planning task. Do not add a fictional AI approval gate.

**Failure and recovery:**
Make the constraint understandable, preserve relevant planning context and expose a safe next step without promising unavailable information.

**Verification plan:**
- Review a synthetic planning flow at rest with a route inside and outside specified downloaded coverage. Do not test while driving or use anyone’s real location.
- Routing, coverage and freshness signals must be defined by the implementation team before the proposed behaviour can be verified.

## Prepare a design for delivery

**Status:** blocked. These are proposed outputs, not completed product work.

**Delivery slice:**
Proposed: a reviewable prototype for the defined task, with external effects simulated; implementation is not approved.

**Non goals:**
No real navigation, current traffic claim, live routing test, location collection or new AI feature.

**Acceptance criteria:**
- Given a specified offline context, when the interface displays route information, unavailable live information is not presented as current.
- Given a test route outside defined downloaded coverage, when a task is attempted, the relevant limit is explained instead of implying full support.

**State and pattern coverage:**
- Online planning → coverage check → connectivity lost → supported offline task / unavailable information → reconnection; freshness can differ from connectivity.
- Check readable status cues beyond colour, large targets, screen-reader labels and planning at rest; device use and accessibility have not been audited.
- Reuse established patterns where appropriate; no component-library inspection or adoption is claimed.

**Dependencies:**
Routing, coverage and freshness signals must be defined by the implementation team before the proposed behaviour can be verified.

**Release checks:**
Before release, verify the agreed contracts, role and failure cases, accessible interactions and authoritative outcomes in an authorised test environment. None of those live checks have been performed here.

**Measurement plan:**
Propose testing whether people correctly predict the information available in each context. Baseline and field behaviour remain unknown.

## What this exercise establishes

The skills can organise different decision stages without concealing missing evidence. This authored walkthrough demonstrates expected use; it does not establish effectiveness, model reliability or usability. See the [validation report](../validation/REPORT.md) and use the [field-test guide](../validation/FIELD_TEST.md) before claiming real-world benefit.
