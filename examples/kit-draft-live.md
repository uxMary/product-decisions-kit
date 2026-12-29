# Kit: worked decision example

**Basis:** public-documentation desk review plus a synthetic request.

**This is not a product audit.** No claim is made that the named product has the proposed issue or that these changes should ship.

## Starting request

Hypothetical request: make editing a live subscriber automation feel faster.

## People affected

A creator editing an automation; subscribers who may be affected by a later publication.

Source and factual limits: [Visual Automations 2.0 overview](https://help.kit.com/en/articles/18929985-visual-automations-2-0-how-to-use-kit-visual-automations); see the [source register](../validation/sources.md).

## Frame the product problem

**Status:** proposed. These are proposed outputs, not completed product work.

**Request:**
Hypothetical request: make editing a live subscriber automation feel faster.

**User problem:**
Understand whether the friction is editing effort, confidence about what is live, or uncertainty about who a change affects.

**Affected people:**
A creator editing an automation; subscribers who may be affected by a later publication.

**System context:**
Map authoring, draft review, publication and subscriber outcomes as different parts of the journey.

**Options:**
- Improve the explanation of draft versus live state without changing the editor.
- Prototype a scoped review of the proposed change and affected branches.
- Defer new controls if existing behaviour is already understood and the problem is elsewhere.

**Smallest test:**
Use a synthetic automation and ask a creator to explain which version is running before and after a proposed publication. No emails or subscriber records are used.

**Out of scope:**
No real sends, blanket rollback promise, automatic publication or assumption about how every in-flight subscriber is handled.

**Measurement plan:**
Propose observing correct version understanding and completion of a draft edit. Establish baseline and task definition before setting a target.

## Review a complex workflow

**Status:** proposed. These are proposed outputs, not completed product work.

**Task scope:**
Hypothetical request: make editing a live subscriber automation feel faster.

**Actors and states:**
- A creator editing an automation; subscribers who may be affected by a later publication.
- Live version running + separate draft editing → review → publish attempt → confirmed live version / failure / unknown result; inspect in-flight subscriber handling separately.

**Risks to inspect:**
Risk to inspect: edit completion may be mistaken for publication, or publication may be assumed to undo an earlier external effect. Neither is asserted as a current UI defect.

**Recovery:**
Retain the draft after failure and reconcile the published version after an uncertain result. Do not promise to retract emails that were already sent.

**Accessibility checks:**
Check focus across branch review, clear non-colour version labels and announced publication outcomes in a prototype.

**Coverage:**
Documentation and a hypothetical task only. No live screens, keyboard test, system result or participant behaviour was observed.

**Verification plan:**
- Use a synthetic automation and ask a creator to explain which version is running before and after a proposed publication. No emails or subscriber records are used.
- Product and Engineering must specify version reconciliation and in-flight subscriber semantics; no contract is invented.

## Turn research into shared priorities

**Status:** blocked. These are proposed outputs, not completed product work.

**Evidence inventory:**
No interviews, analytics or customer findings were supplied. Platform documentation (if listed) constrains the exercise; it is not research evidence.

**Opportunities:**
Understand whether the friction is editing effort, confidence about what is live, or uncertainty about who a change affects.

**Provisional priorities:**
Propose establishing version and affected-audience understanding before optimising edit speed. Research and capacity are not supplied.

**Workshop plan:**
Proposed 30-minute decision workshop: pre-read the task and evidence limits; identify the disputed assumption; compare options with Product and Engineering; agree the next small test, an owner and a revisit trigger. The workshop has not occurred.

**Agreements and dissent:**
Possible trade-off: minimise clicks versus preserve confidence about a consequential change. Test a concise review instead of assuming either side wins. No actual agreement or dissent has been recorded.

**Ownership:**
Unassigned. Seek the relevant Product, Engineering and Research partners; no named person has committed.

**Revisit trigger:**
Revisit after the small test or an authoritative system contract changes; do not invent a delivery date.

## Review AI actions and user control

**Status:** proposed. These are proposed outputs, not completed product work.

**Ai role:**
An AI authoring aid is optional. A proposed automation is different from a live campaign and should remain editable.

**Context and authority:**
Describe access to draft content separately from the authority to publish. Subscriber effects require the relevant product/engineering contract.

**Proposal approval execution:**
Live version running + separate draft editing → review → publish attempt → confirmed live version / failure / unknown result; inspect in-flight subscriber handling separately.

**Controls:**
Let a creator inspect material changes before consequential publication; allow ordinary draft edits without repeated approval.

**Failure and recovery:**
Retain the draft after failure and reconcile the published version after an uncertain result. Do not promise to retract emails that were already sent.

**Verification plan:**
- Use a synthetic automation and ask a creator to explain which version is running before and after a proposed publication. No emails or subscriber records are used.
- Product and Engineering must specify version reconciliation and in-flight subscriber semantics; no contract is invented.

## Prepare a design for delivery

**Status:** blocked. These are proposed outputs, not completed product work.

**Delivery slice:**
Proposed: a reviewable prototype for the defined task, with external effects simulated; implementation is not approved.

**Non goals:**
No real sends, blanket rollback promise, automatic publication or assumption about how every in-flight subscriber is handled.

**Acceptance criteria:**
- Given a running version and an edited draft, when the draft is saved, the proposed interface still identifies which version is live.
- Given an uncertain publish result, when the creator returns, the product reconciles the live version before offering a potentially duplicate publication.

**State and pattern coverage:**
- Live version running + separate draft editing → review → publish attempt → confirmed live version / failure / unknown result; inspect in-flight subscriber handling separately.
- Check focus across branch review, clear non-colour version labels and announced publication outcomes in a prototype.
- Reuse established patterns where appropriate; no component-library inspection or adoption is claimed.

**Dependencies:**
Product and Engineering must specify version reconciliation and in-flight subscriber semantics; no contract is invented.

**Release checks:**
Before release, verify the agreed contracts, role and failure cases, accessible interactions and authoritative outcomes in an authorised test environment. None of those live checks have been performed here.

**Measurement plan:**
Propose observing correct version understanding and completion of a draft edit. Establish baseline and task definition before setting a target.

## What this exercise establishes

The skills can organise different decision stages without concealing missing evidence. This authored walkthrough demonstrates expected use; it does not establish effectiveness, model reliability or usability. See the [validation report](../validation/REPORT.md) and use the [field-test guide](../validation/FIELD_TEST.md) before claiming real-world benefit.
