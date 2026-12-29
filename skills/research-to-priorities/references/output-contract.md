# Optional machine-readable review record

Human-readable Markdown is the default. Use this contract only if requested or for the bundled evaluation fixtures. It checks evidence references and review structure, not whether a recommendation is correct.

Required top-level fields: `schemaVersion` (1), `skill` (`research-to-priorities`), `scenario` (non-empty string), `status` (`proposed`, `blocked` or `ready-for-review`), `evidence` (array), `basis` (array of evidence IDs), `artifact` (object), `openQuestions` (array), and `limitations` (non-empty string array).

Each evidence record has a unique `id`, `type` (`public-documentation`, `provided-research`, `provided-requirement`, `direct-observation` or `synthetic-scenario`), and `summary`. Public documentation also needs `source` with an HTTPS URL. Synthetic data is for practice only, not actual research.

The artifact needs these fields, each with a non-empty string or non-empty array of strings: `evidence_inventory`, `opportunities`, `provisional_priorities`, `workshop_plan`, `agreements_and_dissent`, `ownership`, `revisit_trigger`.

Each open question has `question` (string), `blocking` (boolean), and `owner` (string; use `unassigned` if not known). A blocking question requires overall status `blocked`.

Include `basis` (array of evidence IDs) for the overall proposal; IDs must exist in evidence. An empty basis is allowed only with a limitation explicitly stating no supporting evidence was supplied. All bundled example decisions are proposals, not product audits or verified outcomes. Do not add scores, invented research metrics or approval/launch claims.
