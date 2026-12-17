# Skill Architect

**Author:** JenX  
**Status:** v2.0.0 (released 2026-12-17)  
**License:** MIT

Standardize skill design, construction, testing and maintenance for efficient, effective and independent execution.

## Structure

- [SKILL.md](SKILL.md) — activation and routing.
- [OPERATING_MANUAL.md](OPERATING_MANUAL.md) — design and acceptance workflow.
- [USER_INTERFACE.md](USER_INTERFACE.md) — interaction and approvals.
- [INDEPENDENT_AUDITOR.md](INDEPENDENT_AUDITOR.md) — reusable auditor invoked in a fresh conversation.
- [TEST_CASES.md](TEST_CASES.md) — retained scenario test cases.
- [tools/validate_skill.py](tools/validate_skill.py) — read-only Python structural checks.
- [tests/test_validate_skill.py](tests/test_validate_skill.py) — validator unit tests.

Generated skills use the three core files and do not depend on Skill Architect or its auditor during execution.

## Usage

For normal use, load the accepted version's entry file and dependencies using your AI platform's supported method, or place its files together in an accessible workspace. Load staged candidates only for authorized tests and audit. Invoke `#skill archi`, `#skill_archi` or `//skill architect` with the requested task.

Follow the [Operating Manual](OPERATING_MANUAL.md), section 4, for staging, independent audit, human acceptance and release. Use the prepared audit handoff to return findings to the original design conversation.

With Python 3 available, run the structural check:
```sh
python3 -B tools/validate_skill.py /path/to/skill
```
Use `python` instead if that is your installed Python 3 command. The validator is standard-library only. Its output lists what it checks and does not check; the auditor and human review cover the rest. No paid API or automatic chat launcher is required.

## Validation status

Prior beta versions were manually exercised with representative scenarios in ChatGPT and an audit-and-fix example in Claude. The revised validator has [automated tests](tests/test_validate_skill.py) (`python3 -B -m unittest discover -s tests`). Fresh-conversation handoffs and end-to-end results on supported AI platforms require live verification; do not infer automatic activation, platform installation or model compliance from these files.

Report reproducible failures with the platform, task, expected result and observed evidence, excluding sensitive information.
