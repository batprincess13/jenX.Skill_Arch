# Skill Architect

**Author:** Jenny Delumen-Buenaobra  
**Status:** v2 beta — independent cold-start and live behavioral testing pending  
**License:** MIT

Skill Architect is an instruction-based design skill for creating, auditing, revising, testing, and maintaining reusable AI skills. It emphasizes objective preservation, proportionate architecture, selective context loading, explicit execution contracts, evidence-based validation, and reliable completion.

## Files

- [SKILL.md](SKILL.md) — entry point, activation, routing, and completion requirements.
- [OPERATING_MANUAL.md](OPERATING_MANUAL.md) — functional design and validation specification.
- [USER_INTERFACE.md](USER_INTERFACE.md) — user interaction and authorization rules.

## Usage

Place these three files together in a workspace accessible to your AI assistant. In a platform with compatible skill support, follow that platform’s skill installation procedure; otherwise, direct the assistant to read `SKILL.md` and its declared dependencies. Invoke the skill explicitly with `#skill archi`, `#skill_archi`, or `//skill architect`, followed by the requested design, audit, revision, or testing task.

Example: `//skill architect Design a reusable skill for reviewing monthly operational reports.`

The skill does not grant tool permissions, create automatic event hooks, or independently enforce model compliance. Actual execution depends on the host platform, authorized tools, and available evidence. No external architecture or validator is required.

## Validation status

The release package has been checked for valid entry metadata and resolvable local Markdown links. Independent cold-start and live behavioral testing have not yet been completed. Treat this as a beta, not a guarantee of execution reliability.

Contributions and reproducible issue reports are welcome. When reporting a failure, include the platform, task, expected outcome, actual outcome, and relevant evidence, excluding sensitive information.
