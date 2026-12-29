# Product Decisions Kit

**Seven practical skills for product decisions, inclusive UX and microinteraction reviews.**

Created by **Mary Rose Mathew**, a hands-on product design lead working across complex enterprise workflows and AI-assisted product experiences. The kit makes the questions, trade-offs and evidence behind a design decision easier to inspect and reuse. Content and implementation were developed with AI assistance and human-directed review.

Use the skills in an assistant that supports local skills, copy a prompt into your preferred chat tool, or work through a template yourself. No API key, subscription or runtime dependency is included or required by this repository.

**Start here:** [Pick a skill](#pick-the-decision-you-need-to-make) · [See a worked example](examples/kit-draft-live.md) · [Download all seven](downloads/all-skills.zip?raw=1) · [Read the validation limits](validation/REPORT.md)

## Pick the decision you need to make

| Your question | Use this skill | What you leave with | Copy without installing |
|---|---|---|---|
| What is the real problem behind this request? | [Frame the product problem](skills/frame-product-problem/SKILL.md) | A problem brief, options and the smallest useful test | [Prompt](prompts/frame-product-problem.md) |
| Where could this task break down? | [Review a complex workflow](skills/review-product-workflows/SKILL.md) | Evidence-labelled risks, recovery questions and a verification plan | [Prompt](prompts/review-product-workflows.md) |
| What should we prioritise after research? | [Turn research into shared priorities](skills/research-to-priorities/SKILL.md) | Traceable opportunities, a decision workshop and recorded agreements or dissent | [Prompt](prompts/research-to-priorities.md) |
| Can people understand and control the AI? | [Review AI actions and user control](skills/review-ai-interactions/SKILL.md) | A review of context, authority, action boundaries and recovery | [Prompt](prompts/review-ai-interactions.md) |
| What must be clear before Engineering builds this? | [Prepare a design for delivery](skills/prepare-design-delivery/SKILL.md) | A scoped slice, acceptance criteria, dependencies and release checks | [Prompt](prompts/prepare-design-delivery.md) |
| Who could this experience exclude? | [Review inclusive UX](skills/review-inclusive-ux/SKILL.md) | Person-context barriers, proposed alternatives and scoped verification | [Prompt](prompts/review-inclusive-ux.md) |
| What feedback or transition helps this task? | [Review microinteractions](skills/review-microinteractions/SKILL.md) | Trigger/state/feedback specification, reduced/no-motion alternative and recovery cases | [Prompt](prompts/review-microinteractions.md) |

Use one skill for a focused decision. Use several in sequence when starting a project from scratch. They share evidence standards, but they have different outputs and stopping points. A proposed priority is not an agreement; a design review is not implementation verification.

## Focused reviews with credited guidance

The [inclusive UX and microinteraction reviewers](principles/README.md) draw on selected Microsoft, Google/Material, Apple, Nielsen Norman Group and W3C resources. The library links to originals, distinguishes source authority and records access limits. It contains original questions rather than copies of vendor toolkits.

**Try inclusive UX:** “Review this report-selection task. I have only a screenshot. Identify visible concerns and inclusion risks, and keep keyboard, screen-reader and other unavailable tests explicit.”

**Try microinteractions:** “Review the proposed save feedback. Separate pending work from confirmed success. Suggest normal and no-motion behaviour, focus/announcements and recovery, using our existing component system.”

Choose relevant checks instead of claiming to check everything. [See the source and evidence guide](principles/README.md).

## Try it in ten minutes

1. Open the prompt for the decision you need to make and paste it into your AI tool.
2. Replace its context line with your product, task, audience and permitted material. State what the tool can actually inspect.
3. Ask for a first draft. Check the evidence, assumptions and unresolved decisions.
4. Refine one important trade-off and use the output in a conversation with the relevant people.

Example request:

> Use the problem-framing skill. We are considering a retry action when a payment result is delayed. Help me distinguish the user problem from the requested feature. Use this as a hypothetical design exercise; no live transaction or customer data is available.

If research is missing, expect a research plan or provisional options. If a critical contract is missing, expect a blocker. Those are useful outputs, not failures to complete a template.

## Install only what you need

Download and unzip one archive below, or [all seven](downloads/all-skills.zip?raw=1). Each archive contains a standalone skill folder, its template, output guidance and the MIT licence. Place a skill folder directly in your tool's supported skills directory, with `SKILL.md` immediately inside it. Follow your tool's discovery/reload instructions. Skill discovery and file access depend on the host tool; the plain prompts need no installation.

- [Problem framing](downloads/frame-product-problem.zip?raw=1)
- [Workflow review](downloads/review-product-workflows.zip?raw=1)
- [Research to priorities](downloads/research-to-priorities.zip?raw=1)
- [AI interaction review](downloads/review-ai-interactions.zip?raw=1)
- [Delivery preparation](downloads/prepare-design-delivery.zip?raw=1)
- [Inclusive UX review](downloads/review-inclusive-ux.zip?raw=1)
- [Microinteraction review](downloads/review-microinteractions.zip?raw=1)

You can also use the editable Markdown templates under each skill's `assets/` directory without an AI tool. Machine-readable records are optional; human-readable documents are the default.

## Worked examples

The first six examples apply the original five product-decision skills to the same task, making their boundaries visible. Four focused examples below demonstrate the two reviewers. Requests, proposed changes and outputs are authored exercises. The named companies did not provide these briefs, adopt the kit or endorse it.

| Example | Decision pressure it explores |
|---|---|
| [Supabase: data and role context](examples/supabase-data-context.md) | Diagnose the problem before changing access |
| [Kit: draft versus live automation](examples/kit-draft-live.md) | Preserve clarity while editing consequential workflows |
| [Claude: a connected-service action](examples/claude-connector-action.md) | Separate a proposal, authority and execution |
| [Google Maps: an offline task](examples/maps-offline-context.md) | Explain degraded capability instead of promising parity |
| [Google Pay India: an uncertain outcome](examples/pay-uncertain-outcome.md) | Handle uncertainty before proposing another action |
| [Fictional contextual assistant](examples/contextual-assistant-fictional.md) | Distinguish selected scope and one-time versus recurring intent |

**Focused reviewer examples:** [Card move alternatives](examples/fictional-sort-inputs.md) · [Cursor effect](examples/fictional-cursor-effect.md) · [Asynchronous save feedback](examples/fictional-async-feedback.md) · [Card Sort Kit source inspection](examples/card-sort-code-review.md).

Read the [source register](validation/sources.md) for the bounded product facts and access limits. OSRIN RIN is not publicly evaluated here; no proprietary company material is included. The contextual-assistant example is fictional and must not be presented as RIN work.

## What has been checked?

The kit has been **desk-reviewed against five documented product scenarios and one fictional assistant scenario**. The [validation report](validation/REPORT.md) explains the improvements that review prompted, the coverage, and the remaining gaps.

There are 38 inspectable example records: the initial 30 authored walkthrough records, six focused fictional reviews and two code-scoped reviews of a pinned public Card Sort Kit commit. Automated checks cover their structure and evidence references, blocked-readiness contradictions, local links and reproducible downloads. They do not establish that an AI will reliably follow a skill, that a product has a usability defect, or that the kit improves delivery outcomes. No live product accounts, transactions, participant studies or independent model evaluation were used. The code-scoped review is explicitly separated from runtime and assistive-technology testing.

To establish practical value, use the [field-test guide](validation/FIELD_TEST.md) and report the result through the contribution template. Claims should follow evidence, not the number of files or check marks.

## Useful companions

- [Task-based heuristic checklist](checklists/workflow-heuristics.md): original review questions with attribution to Nielsen's heuristics and W3C accessibility guidance.
- [Card Sort Kit](https://github.com/uxMary/card-sort-kit): an independent companion when a problem calls for information-architecture research. Card sorting is one possible method, not a mandatory step.

## Check or contribute

Python 3 is needed only for repository checks and packaging; using the prompts/templates does not require it.

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate.py
python3 scripts/package.py --check
```

See [CONTRIBUTING.md](CONTRIBUTING.md). Useful contributions include anonymised field tests, failures, clearer decision boundaries and evidence-backed examples. Keep private research and credentials out of public issues.

MIT licensed for this kit's original content. Referenced product documentation, standards and trademarks remain with their respective owners. See [LICENSE](LICENSE).
