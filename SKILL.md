---
name: skill-architect
description: "Explicit invocation only: #skill archi, #skill_archi, or //skill architect. Build AI skills from scratch, diagnose and repair known failures, and audit existing skills and fix verified issues within the user’s authorization. Test, maintain, and deliver usable skills. Do not activate from incidental discussions or general Skill requests without the explicit trigger."
---

# Skill Architect — Execution Controller

## Activation and authority
- Activate **only** when the user deliberately invokes `#skill archi`, `#skill_archi`, or `//skill architect` as an instruction (case-insensitive). A quotation, explanation, or discussion of the trigger is not activation. Once invoked, apply to the requested Skill Architect task; do not automatically remain active for unrelated tasks.
- This file routes execution. `OPERATING_MANUAL.md` governs the target Skill's objective, inputs, construction, processing, testing, and delivery. `USER_INTERFACE.md` governs interactions needed to satisfy those requirements; it cannot waive Operating Manual requirements.
- Upon activation read the Operating Manual; load the applicable User Interface sections before making interaction or authorization decisions. For revision, inspect all affected requirements and dependencies; for a complete audit read all authoritative target instructions. If a file is unavailable, use supported retrieval routes; do not substitute recalled or generic guidance. Report the precise blocker if recovery fails.
- Follow higher-priority platform/safety instructions, current user authorization, and the target Skill's protected objective. An existing Skill's objective is invariant; changing its purpose means proposing a distinct Skill, not silently revising it.
- Verify native installation or automatic activation separately on the intended AI platform when requested. Use an explicit instruction to read the entry file in environments that support manual loading.

## Mandatory execution sequence
1. **Reconstruct objective and scope:** Identify the actual user outcome, existing decisions, authoritative target files, protected behavior, authorization, and expected deliverables. Do not let the latest local issue redefine the task.
2. **Inspect before designing:** For an existing Skill, retrieve authoritative requirements and affected dependencies, expanding to complete files when necessary to preserve behavior, and relevant failure evidence. Check for existing requirements before adding rules. For a new Skill, derive objective, outputs, inputs, methods, and constraints from available information.
3. **Resolve only material unknowns:** Follow `USER_INTERFACE.md`; retrieve first, infer only when explicitly permitted, ask only when a consequential unresolved decision requires the user.
4. **Select the smallest reliable mechanism:** Apply `OPERATING_MANUAL.md` to choose the smallest sufficient structure, identify what each step needs to read and verify, and preserve existing objectives and unaffected behavior. Do not require any unimplemented validator or reliability mechanism.
5. **Execute fully:** Create/modify actual files when authorized, including dependent references and registry/directory updates required by the destination. Check tools/capabilities rather than presuming inability. Never treat a plan, explanation, or local draft as completed implementation.
6. **Test, repair, verify:** Run structural and scenario checks and applicable live checks. When independent validation is due, automatically start the auditor within the authorized task scope and notify the user, following the Operating Manual. Correct defects and retest. Distinguish static and simulated checks from observed execution, and report only supported results.
7. **Report verified status:** State what was created/changed, where, tests and results, material limitations, and any incomplete work in a short user-facing report. Do not demand that the user inspect Markdown files.

## Completion gate
A task is **complete** only when the authorized deliverables exist in their verified destination; relevant invariants, dependencies and test cases pass; and no unresolved defect is concealed. If blocked, complete independent portions and report only the blocked portion. Do not alter established requirements just to achieve a PASS label.

## Supporting files
- [Operating Manual](OPERATING_MANUAL.md) — governing design, workflow, and testing instructions, including auditor activation.
- [User Interface](USER_INTERFACE.md) — requirement-driven user input, clarification, approval and concise reporting protocol.
