# Supabase: worked decision example

**Basis:** public-documentation desk review plus a synthetic request.

**This is not a product audit.** No claim is made that the named product has the proposed issue or that these changes should ship.

## Starting request

Hypothetical request: add a wizard that fixes an empty table result automatically.

## People affected

A developer building an application; the application user whose data access differs from the developer’s dashboard context.

Source and factual limits: [Tables and data](https://supabase.com/docs/guides/database/tables); see the [source register](../validation/sources.md).

## Frame the product problem

**Status:** proposed. These are proposed outputs, not completed product work.

**Request:**
Hypothetical request: add a wizard that fixes an empty table result automatically.

**User problem:**
A person may confuse a data problem with an access-context problem. Establish which task and role produced the empty result before choosing a wizard.

**Affected people:**
A developer building an application; the application user whose data access differs from the developer’s dashboard context.

**System context:**
Trace the application request, active role, expected records and documented access rules. Do not equate a successful owner-context query with the application user’s access.

**Options:**
- Improve contextual diagnosis and help without changing access rules.
- Prototype a guided explanation that distinguishes no matching data, unavailable access and request failure.
- Retain the existing path if research shows the issue is elsewhere.

**Smallest test:**
Ask representative developers to diagnose a synthetic empty-result case under two specified roles; observe the explanation they form and the next action, without changing production permissions.

**Out of scope:**
No automatic privilege changes, policy bypass, new SQL engine or claim that the current dashboard is defective.

**Measurement plan:**
Propose measuring correct diagnosis and completion of the permitted task in a pilot. Baseline, target and production exposure are unknown.

## Review a complex workflow

**Status:** proposed. These are proposed outputs, not completed product work.

**Task scope:**
Hypothetical request: add a wizard that fixes an empty table result automatically.

**Actors and states:**
- A developer building an application; the application user whose data access differs from the developer’s dashboard context.
- Request not started → loading → empty result / error / permitted data → explanation or escalation; include role changes and stale results.

**Risks to inspect:**
Risk to inspect: an empty result could be described as missing data when it actually depends on context. Occurrence and current UI treatment are uninspected.

**Recovery:**
Preserve the task and show the relevant context; ask the responsible engineer to confirm the access contract before suggesting a fix.

**Accessibility checks:**
Test keyboard access to diagnosis details, meaningful empty/error text and status announcements; this is a test plan, not an accessibility pass.

**Coverage:**
Documentation and a hypothetical task only. No live screens, keyboard test, system result or participant behaviour was observed.

**Verification plan:**
- Ask representative developers to diagnose a synthetic empty-result case under two specified roles; observe the explanation they form and the next action, without changing production permissions.
- Engineering must define the diagnostic signals and role-specific test contract before implementation can be approved.

## Turn research into shared priorities

**Status:** blocked. These are proposed outputs, not completed product work.

**Evidence inventory:**
No interviews, analytics or customer findings were supplied. Platform documentation (if listed) constrains the exercise; it is not research evidence.

**Opportunities:**
A person may confuse a data problem with an access-context problem. Establish which task and role produced the empty result before choosing a wizard.

**Provisional priorities:**
First distinguish the causes with users and Engineering; postpone a permission-changing wizard. This is a proposed sequencing decision, not an agreed roadmap.

**Workshop plan:**
Proposed 30-minute decision workshop: pre-read the task and evidence limits; identify the disputed assumption; compare options with Product and Engineering; agree the next small test, an owner and a revisit trigger. The workshop has not occurred.

**Agreements and dissent:**
Possible disagreement: a stakeholder wants fewer steps while Engineering needs explicit role context. Resolve the disputed need through a small diagnosis task; no stakeholder position is presented as an actual quote. No actual agreement or dissent has been recorded.

**Ownership:**
Unassigned. Seek the relevant Product, Engineering and Research partners; no named person has committed.

**Revisit trigger:**
Revisit after the small test or an authoritative system contract changes; do not invent a delivery date.

## Review AI actions and user control

**Status:** proposed. These are proposed outputs, not completed product work.

**Ai role:**
AI is optional for explaining a supplied diagnosis. It should not infer or modify access rules autonomously in this proposed scope.

**Context and authority:**
Read-only, role-scoped context only; any proposed change is separate from permission and execution. Backend access remains authoritative.

**Proposal approval execution:**
Request not started → loading → empty result / error / permitted data → explanation or escalation; include role changes and stale results.

**Controls:**
If AI suggests a consequential change, show its intended scope and require an appropriate authorised review; do not add confirmation to every harmless explanatory read.

**Failure and recovery:**
Preserve the task and show the relevant context; ask the responsible engineer to confirm the access contract before suggesting a fix.

**Verification plan:**
- Ask representative developers to diagnose a synthetic empty-result case under two specified roles; observe the explanation they form and the next action, without changing production permissions.
- Engineering must define the diagnostic signals and role-specific test contract before implementation can be approved.

## Prepare a design for delivery

**Status:** blocked. These are proposed outputs, not completed product work.

**Delivery slice:**
Proposed: a reviewable prototype for the defined task, with external effects simulated; implementation is not approved.

**Non goals:**
No automatic privilege changes, policy bypass, new SQL engine or claim that the current dashboard is defective.

**Acceptance criteria:**
- Given a synthetic empty application result, when the diagnosis is displayed, the active role and result context are distinguishable from a dashboard owner query.
- Given an unresolved access contract, when a change is suggested, the interface does not silently expand access or claim the data is missing.

**State and pattern coverage:**
- Request not started → loading → empty result / error / permitted data → explanation or escalation; include role changes and stale results.
- Test keyboard access to diagnosis details, meaningful empty/error text and status announcements; this is a test plan, not an accessibility pass.
- Reuse established patterns where appropriate; no component-library inspection or adoption is claimed.

**Dependencies:**
Engineering must define the diagnostic signals and role-specific test contract before implementation can be approved.

**Release checks:**
Before release, verify the agreed contracts, role and failure cases, accessible interactions and authoritative outcomes in an authorised test environment. None of those live checks have been performed here.

**Measurement plan:**
Propose measuring correct diagnosis and completion of the permitted task in a pilot. Baseline, target and production exposure are unknown.

## What this exercise establishes

The skills can organise different decision stages without concealing missing evidence. This authored walkthrough demonstrates expected use; it does not establish effectiveness, model reliability or usability. See the [validation report](../validation/REPORT.md) and use the [field-test guide](../validation/FIELD_TEST.md) before claiming real-world benefit.
