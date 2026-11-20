# Goldfish Review Report: Intermediate Zoom-Out Architecture Review (Step 8)

**Target:** `f:/Lab/Trade/03/design_draft.md` (`Lines 1-468`)
**Standards:** `resources/document_standards/zoom-out-standard.md`
**Context:** `zoom_out_report.md`, `comprehension_report.md`, `critic_report.md`, `concepts_brief.md`

## Reviewer Status

| Reviewer | Status |
| --- | --- |
| `egm-zoom-out` | completed |

## Severity Breakdown
* 🔴 **Blocker**: 2
* 🟡 **Major**: 4
* 🟢 **Nit**: 2

---

## Prioritized Findings (Blockers -> Major -> Nits)

### Remediation Over-Engineering in Remote CI Plan Workflow - Severity: Blocker
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** `Lines 60-65` (CUJ 3), `Lines 344-347` (`src/cli/commands/check.ts`)
* **Discrepancy Description**: Remediations proposed in Comprehension (Finding 4) and Critic (Finding 7) to address ephemeral CI wait limits advocate introducing full GitHub/GitLab App integrations, webhook listener daemons, and Git write-back infrastructure. This creates severe YAGNI architectural bloat, converting a lightweight CLI and CI check binary into a stateful, multi-tenant background service.
* **Rationale & Recommendation**: Reject the webhook server/bot daemon architecture. Enforce a **Local-First Pre-Commit Sign-Off** model: feature plan generation (`insight plan`) and approval (`insight approve`) must be performed locally and committed directly into the feature branch. Remote CI (`insight check`) acts strictly as a stateless, read-only gating check verifying the existence, cryptographic hashes, and diff conformance of the committed capsule. If unapproved or missing, CI immediately fails with an actionable remediation message ("Run `insight plan && insight approve <id>` locally and push").

---

### YAGNI Infrastructure Bloat in Off-Repository Artifact Storage Provider - Severity: Blocker
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** `Lines 270-275` (Alternative C), `Lines 314-415` (Target Files)
* **Discrepancy Description**: Previous reviews recommended introducing an `IArtifactStorageProvider` with cloud storage adapters (S3/GCS) and Git orphan branch writers to offload diff traces exceeding 500KB. Introducing cloud storage SDKs, IAM credential handling, and remote network drivers into `@insight/core` violates the self-contained CLI mandate and adds operational complexity for an MVP.
* **Rationale & Recommendation**: Prune external cloud storage drivers. Adopt a zero-external-dependency artifact model: diff traces exceeding 500KB are cached locally in `.insight/.cache/diffs/` (gitignored) and referenced in `manifest.json` via deterministic SHA-256 digests. In remote CI pipelines, rely on native CI build artifact primitives (e.g., GitHub `actions/upload-artifact` or GitLab job artifacts) without embedding cloud storage SDKs in `@insight/core`.

---

### Cryptographic Over-Specification & Secret Distribution Accretion - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** `Line 295` (Security NFR), `Lines 209-226` (Section 3.B)
* **Discrepancy Description**: Line 295 specifies that approvals and audit verdicts are signed with "SHA-256 HMAC digests in `manifest.json`". Implementing HMAC requires shared secret distribution, secret storage, and key rotation across local developer machines and CI runners, creating unnecessary operational overhead.
* **Rationale & Recommendation**: Replace HMAC with standard content-addressed hashing. `manifest.json` requires only standard SHA-256 digests of the normalized markdown body (`plan_hash`) and ingested specification (`spec_hash`), bound to Git's native commit history (`commit_sha` and `approved_by`). This guarantees tamper detection with zero key-distribution infrastructure.

---

### Heuristic Classifier Bloat in Micro-Patch Scope Verification - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** `Lines 165-168` (Section 2.E), `Lines 340-343` (`src/cli/commands/patch.ts`)
* **Discrepancy Description**: Remediating the micro-patch sign-off bypass by attempting to implement fuzzy AI semantic classifiers to differentiate "legitimate implementation drift" from "scope creep" introduces non-deterministic behavior and LLM latency into the patch pipeline.
* **Rationale & Recommendation**: Enforce a deterministic structural AST boundary: parse the patch targets against Markdown sections. If a patch touches contractual sections (`## 1. Requirements Matrix` or `## 4. Architectural Invariants`), `manifest.json` status reverts to `in_review` and requires re-running pre-validation and user approval. If the patch only modifies non-contractual implementation targets (`## 2. In-Scope Modules`), it applies automatically and records an entry in `manifest.json.applied_patches`.

---

### Over-Coupled VCS Abstraction Boundary - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** `Lines 141-155` (Section 2.C), `Lines 380-399` (VCS Target Files)
* **Discrepancy Description**: `IVCSAdapter` combines local Git tree operations with remote review platform interactions, violating Interface Segregation. However, remediating this must avoid introducing heavy network client overhead to local CLI commands.
* **Rationale & Recommendation**: Segregate `IVCSAdapter` into two clean interfaces:
  1. `IVCSProvider`: Read-only diff and file retrieval (`getDiff`, `getFileContent`), implemented locally by `LocalGitProvider` via subprocess and remotely by CI providers.
  2. `IPRReporter`: Remote commenting, annotations, and commit status checks (`postStickySummary`, `createAnnotations`, `setCommitStatus`), instantiated exclusively in CI runner mode (`insight check`).
  Lazy-load remote platform SDKs (`@octokit/rest`, `@gitbeaker/rest`) only when executing `insight check`.

---

### Model Provider Abstraction & Dependency Encapsulation - Severity: Major
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** `Lines 318, 372-378, 404-407`
* **Discrepancy Description**: The draft references undefined internal framework metaphors (`ElephantSynthesizer`, `@antigravity/sdk`) without declaring standard model provider configurations. Remediating this must avoid building an elaborate multi-provider plugin engine.
* **Rationale & Recommendation**: Replace `@antigravity/sdk` and framework metaphors with domain-aligned names (`PlanSynthesisCoordinator`, `StatelessAuditSwarm`) backed by a lightweight `ILLMClient` interface. Support standard environment variables (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `INSIGHT_LLM_ENDPOINT`) and a minimal configuration block in `.insight/config.json`.

---

### Minimalist Bootstrap Scaffolding via Static Indexing - Severity: Nit
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** `Lines 127-130` (Section 2.A), `Lines 324-347` (CLI Commands)
* **Discrepancy Description**: Closing the bootstrap generation gap should not introduce background file watchers or continuous daemon indexing processes.
* **Rationale & Recommendation**: Introduce a static, single-execution `insight init` (or `insight bootstrap`) command that scans top-level modules via Tree-sitter and generates `.insight/bootstrap/repository-map.json` and `component-boundaries.md`.

---

### Latency Optimization in Consensus Challenge Gater - Severity: Nit
* **Reviewer Lens:** `egm-zoom-out`
* **Affected Scope:** `Lines 108-109, 163-164, 409-411`
* **Discrepancy Description**: Spawning an independent LLM challenger agent for every blocker doubles token costs and CI run duration.
* **Rationale & Recommendation**: Run a deterministic AST sanity filter (verifying file path existence and line context) before invoking an LLM challenger. If refutation confidence is below 85%, mark the issue as `Needs Review` rather than spawning iterative multi-turn LLM debates.
