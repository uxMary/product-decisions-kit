# Claude: worked decision example

**Basis:** public-documentation desk review plus a synthetic request.

**This is not a product audit.** No claim is made that the named product has the proposed issue or that these changes should ship.

## Starting request

Hypothetical request: let an assistant turn a conversation summary into an action in a connected service.

## People affected

The person delegating work; people affected by the external action; administrators who control access.

Source and factual limits: [Use connectors to extend capabilities](https://support.claude.com/en/articles/11176164-use-connectors-to-extend-claude-s-capabilities); see the [source register](../validation/sources.md).

## Frame the product problem

**Status:** proposed. These are proposed outputs, not completed product work.

**Request:**
Hypothetical request: let an assistant turn a conversation summary into an action in a connected service.

**User problem:**
Define the intended task and external effect before treating a natural-language request as authority to act.

**Affected people:**
The person delegating work; people affected by the external action; administrators who control access.

**System context:**
Separate retrieved source material, proposed action, connected identity and execution outcome. Account and connector scope are implementation inputs, not guesses.

**Options:**
- Return an editable action proposal with no external effect.
- Prototype a contextual review and explicit execution boundary for consequential changes.
- Keep the task read-only if authority or value is unclear.

**Smallest test:**
Use a fictional connected task list to ask a person what will change, under whose authority, and what the result means. Run no external tool or connector.

**Out of scope:**
No connector installation, credential collection, claims about all Claude confirmation settings, or assertions that a production action was performed.

**Measurement plan:**
Propose measuring correct prediction of action scope, detection of a wrong target and successful recovery in a prototype. No results are available.

## Review a complex workflow

**Status:** proposed. These are proposed outputs, not completed product work.

**Task scope:**
Hypothetical request: let an assistant turn a conversation summary into an action in a connected service.

**Actors and states:**
- The person delegating work; people affected by the external action; administrators who control access.
- Retrieve → propose → edit → approve when warranted → execute → confirm / partial completion / unknown outcome / failure; permission expiry can interrupt the path.

**Risks to inspect:**
Risk to inspect: a plausible proposal or approval may be mistaken for a completed external action. The current live interface has not been evaluated.

**Recovery:**
Check the external result before retrying an uncertain write; preserve the proposed content and offer an appropriate human hand-off.

**Accessibility checks:**
Test keyboard editing and focus return after a tool outcome, clear pending/success text and accessible error information.

**Coverage:**
Documentation and a hypothetical task only. No live screens, keyboard test, system result or participant behaviour was observed.

**Verification plan:**
- Use a fictional connected task list to ask a person what will change, under whose authority, and what the result means. Run no external tool or connector.
- The connected-service action/result contract, permission enforcement and duplicate handling must be specified and tested in an isolated environment.

## Turn research into shared priorities

**Status:** blocked. These are proposed outputs, not completed product work.

**Evidence inventory:**
No interviews, analytics or customer findings were supplied. Platform documentation (if listed) constrains the exercise; it is not research evidence.

**Opportunities:**
Define the intended task and external effect before treating a natural-language request as authority to act.

**Provisional priorities:**
Propose resolving action scope and outcome verification before increasing autonomy. No stakeholder agreement or engineering estimate is supplied.

**Workshop plan:**
Proposed 30-minute decision workshop: pre-read the task and evidence limits; identify the disputed assumption; compare options with Product and Engineering; agree the next small test, an owner and a revisit trigger. The workshop has not occurred.

**Agreements and dissent:**
Possible conflict: faster delegation versus inspectability. Compare low-risk reads with consequential writes instead of applying one confirmation rule to all work. No actual agreement or dissent has been recorded.

**Ownership:**
Unassigned. Seek the relevant Product, Engineering and Research partners; no named person has committed.

**Revisit trigger:**
Revisit after the small test or an authoritative system contract changes; do not invent a delivery date.

## Review AI actions and user control

**Status:** proposed. These are proposed outputs, not completed product work.

**Ai role:**
AI prepares the proposed action and may explain source context; deterministic product controls must handle authority and result states.

**Context and authority:**
Make actor, target, connected identity and permitted action scope inspectable. Distinguish a personal connection from a shared-credential context without asserting its configuration.

**Proposal approval execution:**
Retrieve → propose → edit → approve when warranted → execute → confirm / partial completion / unknown outcome / failure; permission expiry can interrupt the path.

**Controls:**
Use a review appropriate to consequence and reversibility. Give concise sources and limitations, not private model reasoning or a guarantee of correctness.

**Failure and recovery:**
Check the external result before retrying an uncertain write; preserve the proposed content and offer an appropriate human hand-off.

**Verification plan:**
- Use a fictional connected task list to ask a person what will change, under whose authority, and what the result means. Run no external tool or connector.
- The connected-service action/result contract, permission enforcement and duplicate handling must be specified and tested in an isolated environment.

## Prepare a design for delivery

**Status:** blocked. These are proposed outputs, not completed product work.

**Delivery slice:**
Proposed: a reviewable prototype for the defined task, with external effects simulated; implementation is not approved.

**Non goals:**
No connector installation, credential collection, claims about all Claude confirmation settings, or assertions that a production action was performed.

**Acceptance criteria:**
- Given an editable proposal with no execution, when it is shown, the product does not label the external action complete.
- Given an unknown write result, when recovery is offered, the system checks the authoritative result before allowing a duplicate action.

**State and pattern coverage:**
- Retrieve → propose → edit → approve when warranted → execute → confirm / partial completion / unknown outcome / failure; permission expiry can interrupt the path.
- Test keyboard editing and focus return after a tool outcome, clear pending/success text and accessible error information.
- Reuse established patterns where appropriate; no component-library inspection or adoption is claimed.

**Dependencies:**
The connected-service action/result contract, permission enforcement and duplicate handling must be specified and tested in an isolated environment.

**Release checks:**
Before release, verify the agreed contracts, role and failure cases, accessible interactions and authoritative outcomes in an authorised test environment. None of those live checks have been performed here.

**Measurement plan:**
Propose measuring correct prediction of action scope, detection of a wrong target and successful recovery in a prototype. No results are available.

## What this exercise establishes

The skills can organise different decision stages without concealing missing evidence. This authored walkthrough demonstrates expected use; it does not establish effectiveness, model reliability or usability. See the [validation report](../validation/REPORT.md) and use the [field-test guide](../validation/FIELD_TEST.md) before claiming real-world benefit.
