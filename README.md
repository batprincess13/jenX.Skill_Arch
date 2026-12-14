# Skill Architect

**Author:** Jenny Delumen-Buenaobra  
**Status:** v2 beta

**License:** MIT

Skill Architect helps you build and maintain reusable AI skills from the first idea through testing and delivery.

- **Build from scratch.** Define what the skill must deliver, write its instructions, and test them.
- **Repair an existing skill.** Diagnose a known problem, fix the cause, and retest the affected behavior.
- **Audit and fix an existing skill.** Review the skill against its intended purpose, find gaps or conflicts, and apply and verify fixes within the scope you authorize.

**Auditor activation** starts a separate test conversation automatically when the check is due and notifies you. The auditor receives the skill’s entry point, the files it references, and a realistic task to see whether the instructions stand on their own.

## Three-file architecture

Skill Architect separates routing, execution and verification, and user interaction. A simple skill can cover all three responsibilities in one file.

- [SKILL.md](SKILL.md) — entry point, activation, routing, and completion requirements.
- [OPERATING_MANUAL.md](OPERATING_MANUAL.md) — functional design and validation specification.
- [USER_INTERFACE.md](USER_INTERFACE.md) — user interaction and authorization rules.

## Usage

Skill Architect is designed for AI assistants that can read its instructions and use the tools a task requires. Place these three files together in a workspace accessible to your assistant. In a platform with compatible skill support, follow that platform’s skill installation procedure; otherwise, direct the assistant to read `SKILL.md` and its declared dependencies. Invoke the skill explicitly with `#skill archi`, `#skill_archi`, or `//skill architect`, followed by the requested build, repair, audit, revision, or testing task.

Example: `//skill architect Design a reusable skill for reviewing monthly operational reports.`

The skill does not grant tool permissions, create automatic event hooks, or independently enforce model compliance. Actual execution depends on the host platform, authorized tools, and available evidence. No external architecture or validator is required.

## Validation status

Entry metadata and local Markdown links have been checked. Representative build, repair, and audit-and-fix cases using synthetic inputs have been exercised with manual loading in ChatGPT Work. A manual audit-and-fix test in Claude Opus 5.5 produced revised skill files, structural check results, and a sample walkthrough. Build and repair in Claude, direct GitHub loading in Claude, and automatic activation remain unverified.

Contributions and reproducible issue reports are welcome. When reporting a failure, include the platform, task, expected outcome, actual outcome, and relevant evidence, excluding sensitive information.

## Credits

Jenx originally built and saved Skill Architect as a custom skill in her ChatGPT Library. Later enhancements were influenced by [Don’t Build Agents, Build Skills Instead](https://ai.engineer/talks/CEvIs9y1uog-agent-skills), a talk by Anthropic engineers Barry Zhang and Mahesh Murag, and by Jake Van Clief’s ICM Architect.
