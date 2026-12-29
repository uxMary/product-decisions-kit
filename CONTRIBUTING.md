# Contribute a useful decision example

Start with a task, the decision you needed to make and the material you could actually inspect. Show where an instruction helped or failed. Include contradictory evidence, missing context and the next action; a polished success story alone is less useful.

Use public, permitted or fictional material. Remove personal data, keys, internal documents and identifiable customer information. Do not publish an employer's work without permission. Clearly label synthetic scenarios and distinguish public documentation from participant research.

For a field test, follow [validation/FIELD_TEST.md](validation/FIELD_TEST.md). Report the model/tool and version if available, exact task, supplied inputs, actual output, reviewer feedback and limitations. Do not report an improvement percentage without a defined baseline, measurement method and appropriate evidence.

Changes should preserve the skill decision boundaries and keep each skill independently installable. Add examples or instructions only when they improve a real use case; avoid accumulating generic advice.

Before a pull request:

```sh
python3 -m unittest discover -s tests -v
python3 scripts/validate.py
python3 scripts/package.py
python3 scripts/package.py --check
```

Package changes update the ZIPs. Validators check structure, references, archive freshness and local links. They do not establish product quality or model reliability. Say which checks you actually ran.

For inclusive/microinteraction sources, follow [principles/README.md](principles/README.md). Add original scoped questions, attribute the source, record source type/access/date and include a case where applying a rule blindly would be wrong. Keep source registries in standalone skill packages consistent. Do not replace direct task or assistive-technology evidence with a screenshot or a documentation citation.
