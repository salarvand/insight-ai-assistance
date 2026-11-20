# Goldfish Review Report: Zoom-Out & Inventive Catalyst Audit

**Target:** `f:/Lab/Trade/03/design_draft.md` (`Lines 1-468`)
**Standards:** `resources/document_standards/zoom-out-standard.md`
**Context:** `f:/Lab/Trade/03/concepts_brief.md`

## Reviewer Status

| Reviewer | Status |
| --- | --- |
| `egm-zoom-out` | completed |
| `egm-inventive-catalyst` | completed |

---

## Prioritized Findings (Blockers -> Major -> Nits)

### Security & Governance Bypass in Living Micro-Patch Workflow - Severity: Blocker
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** `Lines 165-168` (Section 2.E) & `Lines 340-343` (`src/cli/commands/patch.ts`)
* **Discrepancy Description**: Section 2.E specifies that executing `insight patch accept <feature-id>` directly merges `plan.patch.md` into `plan.md` and updates `manifest.json` "without invalidating existing approvals". This creates an unrestricted bypass of the governance contract: a developer can implement unauthorized code changes, generate a micro-patch modifying requirements or architectural invariants, and execute `insight patch accept` locally to tamper with `plan.md` while maintaining valid approval status.
* **Rationale & Recommendation**: Apply TRIZ Separation in Condition. Differentiate non-contractual implementation adjustments (internal file paths, local helper signatures) from contractual scope mutations (`[REQ-xx]`, `[ARCH-xx]`, out-of-scope boundaries). Contractual changes must invalidate the sign-off signature, require re-running `PreValidationSwarm` delta checks, and mandate authorized peer re-approval. Non-contractual updates may be merged with an immutable `patch_applied` trail in `manifest.json`.

---

### Unviable Remote CI Plan Approval Workflow & Missing Branch Write-Back - Severity: Blocker
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** `Lines 60-65` (CUJ 3) & `Lines 344-347` (`src/cli/commands/check.ts`)
* **Discrepancy Description**: CUJ 3 describes an automated PR flow where CI detects a missing `plan.md`, posts a sticky comment with the draft plan, and waits for a PR comment `/insight approve` to approve the feature. However, `plan.md` and `manifest.json` reside in the Git repository tree. Remote CI runners in PR workflows (especially from external forks or branch protection rules) operate in read-only sandboxes without push access to head branches. Furthermore, `src/cli/commands/check.ts` only asserts that an approved `plan.md` exists and lacks PR comment webhook event handlers or git commit write-back capabilities.
* **Rationale & Recommendation**: Align operational reality between Git storage and CI execution. Either mandate that feature plans must be generated and signed off locally prior to branch push (failing CI immediately if uncommitted/unapproved), or design a dedicated GitHub/GitLab App with explicit repository write permissions and a webhook event dispatcher to commit approved `plan.md` and `manifest.json` artifacts back to the head branch.

---

### Omission of Dual-Mode Audit (Historical Compliance vs. Current Parity) - Severity: Major
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** `Lines 157-164` (Section 2.D), `Lines 173-186` (Section 3.A), `Lines 404-407` (`src/audit/goldfish_swarm.ts`)
* **Discrepancy Description**: `concepts_brief.md` explicitly resolved the contradiction between feature capsule autonomy and central standards drift by mandating Dual-Mode Auditing: auditing against pinned baselines (`standards_version: "2.1.0"`) while performing parity/drift detection against HEAD standards. In `design_draft.md`, `standards_version` appears as dead frontmatter metadata; the audit swarm, CLI commands, and synthesizer entirely omit dual-mode evaluation and drift reporting.
* **Rationale & Recommendation**: Reinstate dual-mode audit execution in `StatelessAuditor` and `DiffChunker`. The audit engine must ingest both pinned standards slices and repository HEAD standards, reporting historical compliance failures as 🔴 Blockers and new standards drift warnings as 🟡 Majors.

---

### Interface Segregation Principle Violation in `IVCSAdapter` - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** `Lines 141-155` (Section 2.C), `Lines 380-383` (`src/vcs/types.ts`), `Lines 384-387` (`src/vcs/local_git_adapter.ts`)
* **Discrepancy Description**: `IVCSAdapter` combines local Git tree operations (`getDiff`, `getFileContent`) with remote review platform interactions (`postStickySummary`, `createInlineAnnotations`, `setCommitStatus`). `LocalGitAdapter` is forced to implement or throw on remote PR platform methods that are irrelevant during local CLI execution (`insight audit`).
* **Rationale & Recommendation**: Decouple `IVCSAdapter` into two focused interfaces: `IGitSourceAdapter` (read diffs, file trees, commit SHAs locally or via API) and `IPRPlatformNotifier` (post sticky comments, submit review annotations, set commit checks on GitHub/GitLab/Bitbucket).

---

### Missing Bootstrap Generation & Refresh Engine (`insight bootstrap`) - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** `Lines 81-83` (Section 1), `Lines 127-130` (Section 2.A), `Lines 324-347` (CLI Commands)
* **Discrepancy Description**: The codebase comprehension engine depends entirely on pre-computed `.insight/bootstrap/repository-map.json` and `component-boundaries.md`. However, no CLI command, service, or workflow exists to initially generate, validate, or incrementally refresh these bootstrap maps from repository source code.
* **Rationale & Recommendation**: Introduce an `insight bootstrap` (or `insight init`) CLI command backed by `src/comprehension/bootstrap_generator.ts` to perform automated symbol indexing, module graph discovery, and bootstrap map generation.

---

### Missing Storage Backend for Off-Repository Diff Offloading - Severity: Major
* **Reviewer Lens:** `egm-inventive-catalyst`
* **Affected Scope:** `Lines 270-275` (Alternative C), `Lines 209-226` (Section 3.B), `Lines 314-415` (Implementation Plan)
* **Discrepancy Description**: Alternative C specifies that diff patches exceeding 500KB are not committed to Git but offloaded to external artifact caches referenced by SHA-256 digests in `manifest.json`. However, no storage interface, network client, or CI cache integration is defined in the architecture or target files.
* **Rationale & Recommendation**: Define an `IArtifactStorageProvider` supporting zero-dependency Git orphan storage (`refs/insight/diffs/<sha256>`), local packfile caches (`.insight/.cache/`), and cloud CI artifact endpoints (S3/GCS/CI artifacts). Add `src/storage/artifact_storage.ts` to the target files.

---

### Unresolved Jira Offline Credential Storage & Precedence Hierarchy - Severity: Nit
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** `Line 43` (Open Question 1), `Lines 124-126` (Section 2.A), `Lines 356-359` (`src/ingestion/jira_provider.ts`)
* **Discrepancy Description**: Open Question 1 regarding offline Jira authentication token persistence is left unresolved in the architecture, risking credentials being committed to `.insight/config.json`.
* **Rationale & Recommendation**: Formalize the authentication precedence: (1) `INSIGHT_JIRA_API_TOKEN` environment variable, (2) user-level config `~/.insight/credentials` (file mode `0600`), (3) OS system keychain. Prohibit repository-level credential storage.

---

### Ambiguous Branch-to-Capsule Mapping & Collision Risk - Severity: Nit
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** `Lines 50-53` (CUJ 1), `Lines 173-186` (Section 3.A)
* **Discrepancy Description**: CUJ 1 specifies branch `feature/order-stream` with Jira ticket `PROJ-102` producing capsule folder `.insight/features/order-stream/`, while Section 3.A uses `orders-settlement-stream`. The resolution rule mapping ticket keys, Git branch names, and feature IDs lacks deterministic precedence.
* **Rationale & Recommendation**: Explicitly define feature-id resolution: default to normalized Jira key (e.g., `proj-102-order-stream`), falling back to sanitized git branch basename, enforced via kebab-case regex `^[a-z0-9]+(-[a-z0-9]+)*$`.
