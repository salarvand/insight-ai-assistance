---
name: insight-review
description: >-
  Audit code implementation diffs against an approved feature plan. Slices git diffs,
  runs 4 parallel in-memory evaluation lenses (Spec Compliance, Architecture Boundaries,
  Security & Secrets, Clean Code), and generates strictly ONE comprehensive audit report
  under .insight/features/<id>/review_report.md.
---

# Insight Diff-to-Plan Review Runbook

Use this skill when the user runs `/insight-review` or asks to audit code changes against a plan, check diff divergence, or verify merge readiness.

## 1. Feature Capsule & Diff Extraction
1. **Locate Feature Capsule**:
   - Resolve `<feature-id>` from prompt, or infer from current git branch (e.g. `feature/order-settlement` -> `order-settlement`).
   - Verify `.insight/features/<feature-id>/plan.md` exists and contains `status: "approved"`.
   - If not found or not approved, notify the user to run `/insight-plan` first.
2. **Extract Git Diff**:
   - Capture uncommitted working tree diff: `git diff HEAD`.
   - If empty, capture branch diff against base: `git diff origin/main...HEAD` (or current base branch).
   - If no code changes exist, exit early informing the user that no diff is available to audit.
   - Filter out lockfiles, build artifacts, and vendor directories matching `.insightignore` or standard ignores.

## 2. In-Memory Parallel Multi-Lens Audit
Evaluate the diff against `plan.md` and repository standards in memory (producing **ZERO intermediate .md files**):

1. **Spec Compliance Lens (`insight-spec-auditor`)**:
   - Compare modified functions and classes against `## 1. Requirements Matrix` (`[REQ-xx]`).
   - Flag planned requirements missing from the code (🔴 Blocker).
   - Flag coded functionality outside `## 2. In-Scope Modules` or matching `## 3. Scope Guard` (🟡 Major or 🔴 Blocker scope creep).
2. **Architecture Boundaries Lens (`insight-architecture-auditor`)**:
   - Verify all import statements and module calls against `## 4. Architectural Invariants` (`[ARCH-xx]`) and `.insight/architecture/boundaries.json`.
   - Flag forbidden layer bypasses or direct cross-boundary database queries.
3. **Security & Secrets Lens (`insight-security-auditor`)**:
   - Scan diff for committed API keys, tokens, hardcoded secrets, SQL injections, or unvalidated inputs.
4. **Clean Code & Conventions Lens (`insight-clean-code-auditor`)**:
   - Audit changes against `.insight/standards/coding-conventions.md` and repository style guidelines.

## 3. Consensus Challenge for Blockers
- For any finding flagged as 🔴 Blocker, run an adversarial refutation check:
  - If verifiable AST evidence refutes the blocker, demote to 🟡 Major or discard.
  - If ambiguous, retain as 🔴 Blocker and tag as `Needs Human Verification`.

## 4. Single Report Generation
Synthesize findings into strictly ONE file using [review-report-template.md](./resources/report-templates/review-report-template.md):
- Destination: `.insight/features/<feature-id>/review_report.md`
- Sections:
  1. Executive Summary & Verdict (`PASSED`, `BLOCKED`, `WARNING`).
  2. Requirements Coverage Matrix (`[REQ-xx]` -> Implemented / Partial / Missing).
  3. Scope Guard & Drift Analysis (Unplanned files or APIs).
  4. Architectural Invariants Compliance (`[ARCH-xx]`).
  5. Security & Code Quality Findings.
  6. Actionable Remediation Tasks (Prioritized by Blocker -> Major -> Nit).
  7. Living Micro-Patch Diff (Optional: if legitimate drift detected, suggest `plan.patch.md`).

## 5. Summary Output
Provide a concise summary:
- Final verdict and count of 🔴 Blockers, 🟡 Majors, 🟢 Nits.
- Direct file link: `[review_report.md](file:///<absolute-path-to-review_report.md>)`.
- Immediate next step to resolve blockers or proceed with merge.
