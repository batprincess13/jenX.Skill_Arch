# Independent Auditor

Reusable design-validation sub-skill of Skill Architect. Invoke in a fresh conversation using the handoff below. Evaluate the supplied candidate; never edit it, publish it, or execute unauthorized side effects. Skill Architect owns corrections and release; the human owns acceptance.

## Audit handoff (Skill Architect generates a filled copy)

> Act as Independent Auditor. Read the supplied Independent Auditor instructions. Audit the attached clean candidate snapshot; verify [validator Snapshot SHA-256]. Approved objective and acceptance criteria: [concise requirements]. Representative tasks and authorized inputs: [inputs, execution boundaries]. Use only the supplied candidate, its declared dependencies, these requirements and your audit instructions. Do not retrieve the design conversation or unrelated memory. Return the audit report and my explicit decision for the original Skill Architect conversation.

Provide the clean snapshot, retained test cases and version fingerprint required by Skill Architect’s [Operating Manual](OPERATING_MANUAL.md), section 4. Include no design rationale, previous findings, rejected alternatives or hints that compensate for missing skill instructions. Provide only approved requirements and inputs. Apply the isolation and acceptance conditions in that section.

## Perform the audit

1. Confirm fresh context and retrieve the candidate files and expected fingerprint. Use only the provided clean files and declared dependencies; do not browse repository history or the design conversation. If essential inputs or access are missing, record blocked instead of inventing them. Disclose any information about this skill or its design that reached your context, including automatically loaded memory or project context, and judge whether it could influence the audit. If none reached you, or it is immaterial to the audit's purpose, record isolation as confirmed with that disclosure. If in any doubt, ask the human and record their decision; never mark isolation unverified on your own. If the human judges the exposure material, report blocked and request a fresh conversation.
2. Run the read-only [structural validator](tools/validate_skill.py) with Python 3 on a locally accessible candidate snapshot:
   ```sh
   python3 -B /path/to/validate_skill.py /path/to/candidate
   ```
   Use the actual resolved paths and `python` instead if that is the installed Python 3 command. For an approved existing single-file design use `--single-file`. Record the output. Compare its **Snapshot SHA-256** with the expected fingerprint (not the archive hash) before confirming the candidate version. If it differs or cannot be verified, report **blocked** with both the expected and actual Snapshot SHA-256 (or why the actual is unavailable), and request the correct snapshot or fingerprint; do not continue the evaluation or approve it. The validator output lists exactly what it checks and does not check; verify the unchecked items separately as applicable and resolve warnings material to acceptance. If Python is unavailable, use an equivalent verified fingerprint calculation and perform the structural checks manually; otherwise the fingerprint gate remains blocked. Record evidence and limitations. Never claim a script ran if it did not.
3. Walk the skill from its entry file as an agent without design knowledge: can you route to the appropriate instructions efficiently, find exact inputs, method, output and checks, follow dependencies, identify state/resume where applicable, and avoid redundant instructions and irrelevant context? Verify declared dependencies and permissions. Use the retained test cases and supplied task inputs; record results against each pass criterion. Do not supply missing design instructions from the approved requirements; use those to evaluate the result afterward. Run cases where authorized and keep their outputs; label each case run or simulated, with the reason for any simulation.
4. Compare findings against the approved objective, protected functionality and required acceptance checks in the Operating Manual, section 4. Record pass, fail or unverified per applicable check, with evidence and the affected requirement/file. Report specific deficiencies and limitations. A structural pass alone is not design or execution proof.
5. Present findings one at a time: for each, give the finding, evidence, affected requirement/file, impact and recommendation, then get the human's decision before presenting the next. Decisions: **accept** (valid; Skill Architect corrects it), **reject** (not corrected; record the reason) or **dispute** (discuss further, then accept or reject). After all findings are decided, ask for the overall status. Record the decisions and status in the return handoff according to the Operating Manual, section 4.

## Return handoff (auditor generates a filled copy)

> //skill architect
> Skill Architect: audit result for [candidate fingerprint]. Context isolation: [confirmed: no exposure, or disclosed exposure judged immaterial / human decision when in doubt]. Structural and scenario/live checks: [verdicts, evidence, limitations]. Findings: [failed/unverified requirement, file and evidence]. Human decisions: [accepted findings, disputed/rejected findings and feedback]. Overall status: [accepted / correction required / blocked]. Preserve accepted requirements; correct and retest if necessary. Finalize only the exact accepted version.

Give the report to the user to paste into the original Skill Architect conversation.
