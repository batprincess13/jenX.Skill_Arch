# Skill Architect — Operating Manual

## 1. Objective and scope

Standardize skill design, construction, testing and maintenance for efficient, effective and independent execution. Skill Architect builds, repairs, audits and maintains skills; it does not own their operational execution.

Select the requested mode at intake:
- **Build:** start with approved requirements; design and stage a new skill.
- **Repair:** start with failure evidence and the authoritative existing skill; diagnose and stage the correction.
- **Audit:** take the authoritative skill, approved requirements, dependencies and available test evidence; inspect and run applicable checks in section 4; deliver findings with requirement, evidence and verdict; check every applicable requirement is accounted for and unverified findings labeled. Revise only when fixes are authorized.
- **Maintenance:** take the accepted version, existing tests, requested update and current dependency/platform evidence. Compare against approved behavior, rerun relevant checks and identify changed sources, broken routing, obsolete tool capabilities or failed tests as drift. Report verified status or stage an authorized correction and regression-test changed and preserved behavior. Verify changing external facts before finding drift.

A build or any actual revision enters the acceptance workflow in section 4. A review-only audit, maintenance check or other no-change task ends with a verified findings/status report, without staging or releasing a new version.

For existing skills, preserve the objective, triggers, approved functionality, inputs, outputs, permissions and unaffected behavior. A changed purpose is a new skill. Evaluate every change against the complete architecture and downstream dependencies.

## 2. Architecture

Use three core files for new skills; link directly from the entry file to both manuals:
- `SKILL.md`: concise activation and routing.
- `OPERATING_MANUAL.md`: functional requirements, method, execution and checks.
- `USER_INTERFACE.md`: questions, approvals and communication derived from the functional requirements.

An existing authorized single-file skill may retain its structure when all three responsibilities are clear. Do not restructure an existing skill without checking dependencies, collisions, backups and authorization; verify content parity before removing originals.

One responsibility per component; one canonical home per rule or fact; link rather than duplicate, because duplicated rules drift apart and leave the executing model unsure which copy to follow. Separate stable references/templates from run inputs, outputs and evidence. Each consequential stage states its job, exact inputs, method, output and acceptance check. Load only relevant context; add folders, files, adapters or tools only when required by the work. Prefer portable relative references; use verified IDs for external sources. Establish a supported runtime if enforcement, events or concurrency are required.

Keep the auditor and structural validator in Skill Architect, not in generated skills. Generated skills retain their own task-specific execution checks and do not depend on Skill Architect at runtime. Maintain a small `TEST_CASES.md` beside the three core files (or an existing equivalent): each case has an ID, task/input or fixture, expected result and observable pass criterion; cover representative success, missing input, failure and protected behavior as applicable. Link it from the operating manual (entry file for an approved single-file skill); load only for testing or maintenance.

## 3. Design workflow

1. **Establish requirements.** Record objective, outputs and acceptance criteria, inputs/sources, permissions, intended environments, destination, approved decisions and exclusions. For a repair, obtain actual failure evidence. Read the authoritative target files and affected dependencies. Resolve material unknowns using the User Interface; never invent facts or authority.
2. **Diagnose before changing.** Distinguish missing, ambiguous or conflicting instructions from retrieval/activation failure, unavailable tools, missing inputs, execution noncompliance and absent verification. If a correct rule exists, investigate the failure pathway rather than repeat it.
3. **Design in dependency order.** Define output and done state; inputs with sources, permitted defaults and blocking conditions; simplest valid method; actual tools/actions, permissions and recovery; verification and regression checks; then user interaction. Prefer explicit condition/action rules where error-prone. Use documented capabilities and observed behavior; do not invent integrations or treat instructions alone as enforcement.
4. **Build or revise.** Create complete linked candidate components, including proposed changes to affected references, registry/directory entries or platform adapters. Preserve approved behavior; do not apply changes to active routing or installation before acceptance (section 4). For persistent work, retain a concise run record with requirements, decisions, exact versions, stage, evidence, verdicts, blockers and next action; verify it against actual artifacts before resuming.
5. **Precheck.** Run the structural validator described in the [Independent Auditor](INDEPENDENT_AUDITOR.md) and inspect metadata, dependencies, cross-file coherence, redundancy and trigger behavior. Run the target skill’s retained cases; create/update them when requirements change. For Skill Architect, use its [test cases](TEST_CASES.md). Correct defects and rerun relevant checks. Prefer actual runs, keeping their outputs; label any simulated case and why it was not run.

For generated skills, define the evidence, responsible checker and failure action at each consequential boundary. Use code for measurable conditions and human/model judgment where appropriate. A mandatory check must record pass, fail with reason, or unverified with missing evidence; dependent work stops on fail or unverified. A correction invalidates affected checks. Verify actual writes, deployments and installations separately. Try supported alternatives before reporting a capability blocker.

## 4. Independent audit and acceptance

Every build or revision requires independent audit and human acceptance before release.

1. Save a candidate snapshot in an authorized accessible staging location separate from the live or accepted version. Keep active triggers, registry/directory routing, installation and production entry points unchanged, so users keep the accepted version until the candidate passes. The candidate may be loaded explicitly for authorized tests and audit only. Record its exact version, approved requirements and representative test inputs. Prepare a clean copy of the candidate files; exclude repository history, commit messages, design notes, and previous audit evidence, so the auditor judges only what the skill itself says, as a future user or model would. Run the [structural validator](tools/validate_skill.py) on the extracted candidate root and record its **Snapshot SHA-256** as the version fingerprint, not the ZIP file hash; the fingerprint proves the audit and acceptance refer to exactly these files, while a ZIP hash changes with packaging even when the files do not. A fingerprint mismatch or inability to verify it blocks the audit. Set status **Pending Independent Audit**.
2. Use the handoff in [Independent Auditor](INDEPENDENT_AUDITOR.md). Prompt the user to open a fresh conversation outside the design context, with relevant memory/project history unavailable, and paste the prepared handoff. Do not launch a conversation automatically or claim memory was erased.
3. Wait for the auditor's return report in the original design conversation. Verify the report matches the candidate version. The auditor evaluates; Skill Architect alone owns corrections.
4. For rejection or partial acceptance, retain approved results/requirements, diagnose and repair the disputed or failed items, check for regression, create a new snapshot and handoff, and repeat the fresh audit. Do not give the fresh auditor previous findings or design rationale. If the user disputes a finding, resolve it against evidence and approved requirements; do not waive mandatory failures.
5. Require the acceptance checks below to pass and explicit human acceptance of that exact version. Missing mandatory evidence or unresolved mandatory failures leave the candidate pending. A same-session walkthrough does not substitute for the separate audit.
6. With release authorization, finalize the accepted candidate at its destination, verify its files match the approved snapshot, then apply and verify authorized routing, registry/directory and installation changes as applicable. Confirm the intended entry point resolves to the accepted version. Report completion only after required release actions are verified.

### Required acceptance checks

- **Structure:** core presence/routing (or approved legacy exception), readable files, valid YAML and applicable platform metadata rules, declared dependencies, and instruction coherence. Run the portable checker; manually verify unsupported formats and resolve warnings affecting required checks.
- **Scenarios:** run the candidate's retained test cases on a named platform/model setup and keep each actual output as evidence, checked against the case's observable pass criterion; a simulated pass shows only that the instructions appear to cover a case, not that the skill behaves that way. Simulate only cases that cannot be run safely or with available access; label them simulated and state why. Record results and regressions in the run record. Missing applicable test evidence blocks acceptance.
- **Independent audit:** a separate review of the exact clean snapshot, with findings and an isolation record. Isolation exists so prior knowledge of the design or earlier findings cannot shape the results. The auditor discloses any prior skill or design information that reached its context; isolation is confirmed when none did or it was immaterial to the audit's purpose. When in doubt the human decides. If the review is missing, the audit remains pending; exposure the human judges material blocks the audit, and the candidate stays pending until a fresh audit.
- **Live testing:** required when approved requirements depend on actual runtime behavior or to substantiate a claimed capability. Identify required live tests before staging. Otherwise run when supported and authorized, and disclose untested environments without blocking design acceptance. Never claim runtime reliability from simulation.
- **Human acceptance and release:** explicit acceptance of the exact candidate; verify authorized release and entry-point routing afterward.

An audit does not grant permissions. Verify current target-platform constraints before design rather than impose a single platform's limits on every skill.

## 5. Completion

Apply the completion conditions of the selected mode (sections 1 and 4). For genuine blockers, finish independent work and report precisely what remains. Report objective, files and locations, actual checks/results, acceptance status and any unverified deployment or behavior. Do not label a candidate as a finished skill.
