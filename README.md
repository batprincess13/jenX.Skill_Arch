# Skill Architect

**Author:** JenX  
**Status:** v2.0.0 (released 2026-12-17)  
**License:** [MIT](LICENSE)

Builds, repairs, audits and maintains AI skills, with an independent audit and human acceptance before any new or revised skill is released.

## Files

- [SKILL.md](SKILL.md) — entry point: activation and routing.
- [OPERATING_MANUAL.md](OPERATING_MANUAL.md) — modes, design method, audit and release workflow.
- [USER_INTERFACE.md](USER_INTERFACE.md) — questions, approvals and communication.
- [INDEPENDENT_AUDITOR.md](INDEPENDENT_AUDITOR.md) — auditor instructions, run in a separate conversation.
- [TEST_CASES.md](TEST_CASES.md) — retained test cases.
- [tools/validate_skill.py](tools/validate_skill.py) — read-only structural validator (Python 3, standard library).
- [tests/test_validate_skill.py](tests/test_validate_skill.py) — validator unit tests.

## Use

Place the files together where your AI assistant can read them, or install them with your platform's skill support. Activate explicitly with `#skill archi`, `#skill_archi` or `//skill architect`, followed by the task:

```text
//skill architect Design a reusable skill for reviewing monthly operational reports.
```

Activation by trigger phrase is an instruction to the model, not something the platform enforces.

## Validate

```sh
python3 -B tools/validate_skill.py /path/to/skill
python3 -B -m unittest discover -s tests
```

Use `python` if that is your Python 3 command. The validator prints what it checks and what it does not.

## Report issues

Include the platform and model, the task, the expected and actual results, and the evidence. Leave out sensitive information.
