# Goldfish Review Report: Critic Review (Feature Specification & Architecture Audit)

**Target:** `f:/Lab/Trade/03/design_draft.md` (`Lines 1-311`)
**Standards:** `resources/document_standards/feature-spec-standard.md`
**Context:** `f:/Lab/Trade/03/concepts_brief.md`

## Reviewer Status

| Reviewer | Status |
| --- | --- |
| `egm-design` | completed |
| `egm-structural` | completed |
| `egm-style` | completed |

## Severity Breakdown
* 🔴 **Blocker**: 3
* 🟡 **Major**: 5
* 🟢 **Nit**: 4

---

## Prioritized Findings (Blockers -> Major -> Nits)

### Living Micro-Patch Workflow Permits Governance Sign-Off Bypass - Severity: Blocker
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** `Lines 32, 165-168, 245-247`
* **Discrepancy Description**: The specification states that when code departs from an approved `plan.md`, `insight patch accept <feature-id>` merges `.insight/features/<feature-id>/plan.patch.md` into `plan.md` and updates `manifest.json` "without invalidating existing approvals". This creates an unverified governance bypass vulnerability: code that modifies core requirements or architectural invariants can auto-generate a patch and seal it without developer sign-off or pre-validation re-evaluation.
* **Rationale & Recommendation**: Any patch altering requirements (`[REQ-xx]`), in-scope files, or architectural invariants (`[ARCH-xx]`) must trigger pre-validation re-check and require explicit user sign-off before `manifest.json` can be updated.

### Liskov Substitution Principle Violation & Incompatible Semantics in IVCSAdapter - Severity: Blocker
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** `Lines 141-155`
* **Discrepancy Description**: `IVCSAdapter` mandates remote PR comment methods (`postStickySummary`, `createInlineAnnotations`, `setCommitStatus`) on the same interface implemented by `LocalGitAdapter`. For local CLI runs, these methods have no valid semantics. Furthermore, remote platforms differ fundamentally: GitHub Checks API caps inline annotations at 50 per batch, while GitLab and Bitbucket lack equivalent native inline check endpoints and require discussion threads.
* **Rationale & Recommendation**: Split `IVCSAdapter` into `IVCSDiffProvider` (pure diff and file content retrieval supported locally and remotely) and `IPRGovernanceReporter` (remote-only comment, thread, and commit status operations). Define explicit batching for GitHub Checks and discussion-thread fallbacks for GitLab/Bitbucket.

### Circular Plan Hashing Scope in Integrity Manifest - Severity: Blocker
* **Reviewer Lens:** `egm-structural`
* **Affected Scope:** `Lines 173-186, 210-226`
* **Discrepancy Description**: Both `plan.md` frontmatter and `manifest.json` duplicate `spec_hash`, `approved_by`, and `approved_at`, while `manifest.json` introduces `plan_hash`. The document does not define whether `plan_hash` covers the entire `plan.md` file (including YAML frontmatter) or only the markdown body. If it includes frontmatter, mutating frontmatter metadata (`status: approved`, `sign_off.commit_sha`) during sign-off modifies the content hash of the plan being approved.
* **Rationale & Recommendation**: Explicitly define the hashing scope: `plan_hash` must compute SHA-256 over the normalized Markdown body excluding frontmatter, or store all mutable metadata exclusively in `manifest.json` while keeping `plan.md` as an immutable body.

### State Machine Lifecycle Deadlocks & Unhandled Transitions - Severity: Major
* **Reviewer Lens:** `egm-structural`
* **Affected Scope:** `Lines 232-251`
* **Discrepancy Description**: The Mermaid state diagram omits recovery transitions for key operational branches: (1) `PATCH_PROPOSED` only defines `insight patch accept`, leaving `insight patch reject` undefined; (2) `PLAN_PENDING_APPROVAL` lacks a rejection or rework transition; (3) Frontmatter status enum values (`draft | in_review | approved | superseded` at line 181) do not match state machine node identifiers.
* **Rationale & Recommendation**: Add `PATCH_PROPOSED --> AUDIT_BLOCKED: insight patch reject` and `PLAN_PENDING_APPROVAL --> PLAN_REVISE: sign-off rejected`. Align the frontmatter status enum with the state machine macro-states.

### Unresolved Local Jira Credential Storage Architecture - Severity: Major
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** `Lines 42-43, 124-126`
* **Discrepancy Description**: Open Question 1 identifies that storing Jira tokens locally without repository exposure is unresolved. Yet CUJ 1 and `JiraRestProvider` assume `insight plan --jira PROJ-102` works out-of-the-box on developer workstations without defining how credentials are resolved or protected.
* **Rationale & Recommendation**: Resolve Open Question 1 in the technical plan: specify standard hierarchical credential resolution (environment variable `INSIGHT_JIRA_TOKEN`, OS keychain via `keytar`/native secret storage, and interactive CLI prompt on first run).

### Missing Capsule Schemas for spec.md, pre-validation.json, and diff-audit.patch - Severity: Major
* **Reviewer Lens:** `egm-structural`
* **Affected Scope:** `Lines 171-227`
* **Discrepancy Description**: Section 3 provides schemas for `plan.md` and `manifest.json`, but completely omits the data schemas and payload structures for the remaining files mandated by the capsule taxonomy in `concepts_brief.md` (`spec.md`, `pre-validation.json`, and `diff-audit.patch`).
* **Rationale & Recommendation**: Add explicit schema definitions or TypeScript interfaces for `pre-validation.json` (verdict, lens results, blockers list) and `spec.md` (normalized requirement representation).

### Underspecified CI Automated Plan Synthesis Flow in CUJ 3 - Severity: Major
* **Reviewer Lens:** `egm-style`
* **Affected Scope:** `Lines 60-65`
* **Discrepancy Description**: CUJ 3 specifies that when a PR lacks an approved `plan.md`, CI posts a sticky comment with a synthesized plan draft and waits for `/insight approve`. The spec does not explain how CI extracts ticket keys without CLI arguments, whether CI commits the generated `plan.md` to the branch, or how reviewer authorization is verified for PR comments.
* **Rationale & Recommendation**: Detail the CI workflow: explain how CI parses ticket keys from branch names or PR titles, clarify if CI commits the plan draft or stores it ephemerally, and define the authorization check for `/insight approve` using VCS collaborator permissions.

### Non-Deterministic Dispute Resolution in Consensus Challenge Gater - Severity: Major
* **Reviewer Lens:** `egm-design`
* **Affected Scope:** `Lines 108-109, 163-164`
* **Discrepancy Description**: The spec states that when a challenger agent verifies a blocker, "Unverified blockers are demoted to 🟡 Major or discarded". If the challenger hallucinates a refutation or the issue is ambiguous, automatically discarding or demoting creates a false-negative risk for critical defects.
* **Rationale & Recommendation**: Implement a formal arbitration rule: require verifiable AST evidence to demote a blocker. If the dispute is contested or below an 85% confidence threshold, escalate to the PR sticky comment with a "Needs Human Verification" flag rather than silently discarding.

### Framework Metaphor Leaks in Subsystem Architecture - Severity: Nit
* **Reviewer Lens:** `egm-structural`
* **Affected Scope:** `Lines 86, 330, 372`
* **Discrepancy Description**: Architecture diagrams and component names use internal framework metaphors ("Elephant Plan Synthesizer", `ElephantSynthesizer`, `GoldfishSwarm`), violating the unbranded product identity requirement articulated in Goals (line 29) and Alternative B (lines 267-268).
* **Rationale & Recommendation**: Rename internal components to domain-aligned terms, e.g., `PlanSynthesisCoordinator` and `StatelessAuditSwarm`.

### Colloquial Terminology in State Machine Diagram - Severity: Nit
* **Reviewer Lens:** `egm-style`
* **Affected Scope:** `Line 238`
* **Discrepancy Description**: Line 238 uses the colloquial label `"Edit / Re-grill"` on the transition from `PLAN_REVISE` to `PLAN_DRAFT`.
* **Rationale & Recommendation**: Replace `"Edit / Re-grill"` with formal technical phrasing, e.g., `"Update Spec / Re-synthesize"`.

### Missing Observability and Telemetry Specification - Severity: Nit
* **Reviewer Lens:** `egm-style`
* **Affected Scope:** `Lines 290-309`
* **Discrepancy Description**: Section "Non-Functional Requirements" specifies Security, Performance, and Reliability, but lacks an Observability section detailing CLI structured log output, verbosity levels (`--verbose`), or CI telemetry metrics.
* **Rationale & Recommendation**: Add an Observability subsection defining structured JSON log output, CLI verbosity flags, and token usage accounting.

### Redundant Open Question on Diff Size Threshold - Severity: Nit
* **Reviewer Lens:** `egm-style`
* **Affected Scope:** `Lines 44-45, 155, 274, 303`
* **Discrepancy Description**: Open Question 2 lists the maximum diff size threshold as unresolved, but Lines 155 and 303 already establish a concrete 4,000-token chunk threshold and Line 274 specifies a 500KB diff trace cap.
* **Rationale & Recommendation**: Resolve or remove Open Question 2 by cross-referencing the 4,000-token AST hunking and 500KB patch storage limits already defined in the architecture.
