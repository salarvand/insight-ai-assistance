---
name: insight-review
description: >-
  Audit code implementation diffs against an approved feature plan. Slices git diffs,
  runs 4 parallel in-memory evaluation lenses (Spec Compliance, Architecture Boundaries,
  Security & Secrets, Clean Code), and generates strictly ONE comprehensive audit report
  concluding with an Executable Agent Prompt Block under .insight/features/<id>/review.md.
---

# Insight Diff-to-Plan Review Runbook

Use this skill when the user runs `/insight-review` or asks to audit code changes against a plan, check diff divergence, or verify merge readiness.

## 0. Interactive Grill-Me Clarification Gate
1. If `<feature-id>` is not provided in the prompt:
   - Check existing directories under `.insight/features/`.
   - If one or more feature directories exist, use `ask_question`:
     - `question`: "Which feature would you like to review against the current code diff?"
     - `options`:
       - `"(Recommended) <feature-id-1>"`
       - `"<feature-id-2>"`
   - If no directories exist under `.insight/features/`, notify the user that no feature capsules were found and prompt them to run `/insight-plan` first.
2. If multiple base branches or diff targets exist, prompt the user via `ask_question` to confirm the diff range.

## 1. Feature Capsule & Diff Extraction
1. **Locate Feature Capsule**:
   - Resolve `<feature-id>` from prompt or the Grill-Me gate.
   - Verify `.insight/features/<feature-id>/plan.md` exists and contains sign-off status `Approved` (or user approval).
   - If not found, notify user to run `/insight-plan` first.
2. **Extract Git Diff**:
   - Capture uncommitted working tree diff: `git diff HEAD`.
   - If empty, capture branch diff against base: `git diff origin/main...HEAD` (or current base branch).
   - If no code changes exist, exit early informing the user that no diff is available to audit.
   - Filter out lockfiles, build artifacts, and vendor directories matching `.insightignore` or standard ignores.

## 2. In-Memory Parallel Multi-Lens Audit
Evaluate the diff against `plan.md` and repository standards in memory (producing **ZERO intermediate .md files**):

1. **Spec Compliance Lens (`insight-spec-auditor`)**:
   - Compare modified functions and classes against `## 2. Requirements Matrix` (`[REQ-xx]`).
   - Flag planned requirements missing from the code (🔴 Blocker).
   - Flag coded functionality outside `## 4. In-Scope Modules` or matching `## 5. Scope Guard` (🟡 Major or 🔴 Blocker scope creep).
2. **Architecture Boundaries Lens (`insight-architecture-auditor`)**:
   - Verify all import statements and module calls against `## 6. Architectural Invariants` (`[ARCH-xx]`) and `.insight/bootstrap/`.
   - Flag forbidden layer bypasses or direct cross-boundary queries.
3. **Security & Secrets Lens (`insight-security-auditor`)**:
   - Scan diff for committed API keys, tokens, hardcoded secrets, SQL injections, or unvalidated inputs.
4. **Clean Code & Conventions Lens (`insight-clean-code-auditor`)**:
   - Audit changes against repository coding standards and style guidelines.

## 3. Consensus Challenge for Blockers
- For any finding flagged as 🔴 Blocker, run an adversarial refutation check:
  - If verifiable AST evidence refutes the blocker, demote to 🟡 Major or discard.
  - If ambiguous, retain as 🔴 Blocker and tag as `Needs Human Verification`.

## 4. Single Report Generation
Synthesize findings into strictly ONE file using [review-report-template.md](./resources/report-templates/review-report-template.md):
- Destination: `.insight/features/<feature-id>/review.md`
- Sections:
  1. Executive Summary & Verdict (`PASSED`, `BLOCKED`, `WARNING`).
  2. Requirements Matrix Coverage (`[REQ-xx]` -> Implemented / Partial / Missing).
  3. Scope Guard & Drift Analysis (Unplanned files or APIs).
  4. Architectural Invariants Compliance (`[ARCH-xx]`).
  5. Security & Code Quality Findings.
  6. Actionable Remediation Tasks (Prioritized by Blocker -> Major -> Nit).
  7. Living Micro-Patch Diff (Optional: if legitimate drift detected, suggest `plan.patch.md`).
  8. **Executable Agent Prompt Block**: A self-contained fenced code block (` ```markdown ... ``` `) containing unambiguous instructions, targeted files, deterministic fixes, and verification test commands ready for 1-click copying into a downstream agent to finish uncompleted jobs.

## 5. Summary Output
Provide a concise summary:
- Final verdict and count of 🔴 Blockers, 🟡 Majors, 🟢 Nits.
- Direct file link: `[review.md](file:///<absolute-path-to-review.md>)`.
- Immediate next step to resolve blockers or proceed with merge.
