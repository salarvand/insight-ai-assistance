# Consolidated Review Report: Insight Code Governance Platform

**Target Document:** `f:/Lab/Trade/03/design_draft.md`  
**Evaluation Flow:** Uninterrupted Full Flow (Stages 5, 6, 7, 8, 9)  
**Author:** salarvand  
**Date:** 2026-11-20  

---

## 1. Review Execution Summary

| Stage | Reviewer Lens | Scope Evaluated | Status | Primary Findings Summary |
| :--- | :--- | :--- | :--- | :--- |
| **Stage 5: Initial Zoom Out** | `egm-zoom-out`, `egm-inventive-catalyst` | Lines 1–468 (Full) | Completed | Micro-patch sign-off bypass; unviable CI wait model; missing dual-mode audit |
| **Stage 6: Comprehension Test** | `egm-comprehension` | Lines 1–311 / 312–468 | Completed | Internal framework metaphors leak; missing bootstrap generation; unconfigured LLM credentials |
| **Stage 7: Critic Review** | `egm-design`, `egm-structural`, `egm-style` | Lines 1–311 (Feature) | Completed | `IVCSAdapter` LSP violation; circular plan hashing; state machine recovery gaps |
| **Stage 8: Intermediate Zoom Out** | `egm-zoom-out` | Lines 1–468 (Full) | Completed | YAGNI remediation pruning: reject webhook daemon & cloud storage; enforce local-first sign-off |
| **Stage 9: Implementation Readiness** | `egm-implementation-readiness`, `egm-codebase-details`, `egm-style` | Lines 312–468 (Detailed) | Completed | Missing build/lint configs; `tsc --noEmit` contradiction; incomplete unit test plan; Tree-sitter WASM |

---

## 2. Consolidated Actionable Tasks (Prioritized)

### 🔴 Blocker Remediation Tasks

#### Task 1: Enforce Deterministic Micro-Patch Governance Boundaries
*   **Problem**: `insight patch accept` previously updated `manifest.json` without invalidating approvals, allowing developers to alter requirements or architecture invariants without peer oversight.
*   **Consolidated Fix**: Apply structural AST section gating in `src/cli/commands/patch.ts`. If a patch modifies contractual sections (`## 1. Requirements Matrix` or `## 4. Architectural Invariants`), `manifest.json` status reverts to `in_review` and mandates re-running pre-validation and user sign-off. If only implementation files (`## 2. In-Scope Modules`) change, the patch applies automatically and logs an entry in `manifest.json.applied_patches`.
*   **Traceability**: Zoom Out Finding 1, Critic Finding 1, Intermediate Zoom Out Finding 4.

#### Task 2: Standardize on Local-First Pre-Commit Sign-Off & Stateless CI Check
*   **Problem**: Attempting to generate, inspect, and approve plans inside ephemeral CI runners (CUJ 3) is infeasible due to timeout limits, permission boundaries, and Git write-back requirements. Proposed webhook bot daemons introduce severe YAGNI bloat.
*   **Consolidated Fix**: Mandate that feature plans must be generated (`insight plan`) and approved (`insight approve`) locally, committed directly to the feature branch. Remote CI (`insight check`) operates as a stateless, read-only gate verifying file existence, cryptographic hashes, and diff conformance. If unapproved or missing, CI fails immediately with actionable instructions ("Run `insight plan && insight approve <id>` locally and push").
*   **Traceability**: Comprehension Finding 4, Zoom Out Finding 2, Critic Finding 7, Intermediate Zoom Out Finding 1.

#### Task 3: Purge Leaked Framework Metaphors & Introduce Vendor-Neutral `ILLMClient`
*   **Problem**: Unbranded product identity is compromised by leaked framework terms (`ElephantSynthesizer`, `GoldfishSwarm`, `EGM`, `Re-grill`), and direct coupling to `@antigravity/sdk` lacks model configuration schemas.
*   **Consolidated Fix**: Rename all components to domain-aligned identifiers: `PlanSynthesisCoordinator`, `StatelessAuditSwarm`, `PreValidationDispatcher`. Replace `@antigravity/sdk` with a clean `ILLMClient` interface supporting standard environment variables (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `INSIGHT_LLM_ENDPOINT`) and an LLM configuration block in `.insight/config.json`.
*   **Traceability**: Comprehension Finding 1 & 3, Critic Finding 9, Readiness Finding 3, Intermediate Zoom Out Finding 6.

#### Task 4: Add Static Repository Scaffolding & Bootstrap Generator (`insight init`)
*   **Problem**: The codebase comprehension engine assumes `.insight/bootstrap/` maps already exist, but no command or handler exists to generate or refresh them.
*   **Consolidated Fix**: Add `src/cli/commands/init.ts` (`insight init` / `insight bootstrap`) and `src/comprehension/bootstrap_generator.ts`. The command statically scans repository modules via Tree-sitter and generates `.insight/bootstrap/repository-map.json` and `component-boundaries.md`.
*   **Traceability**: Comprehension Finding 2, Zoom Out Finding 5, Readiness Finding 4, Intermediate Zoom Out Finding 7.

#### Task 5: Interface Segregation: Split `IVCSAdapter` into Diff Provider and PR Notifier
*   **Problem**: `IVCSAdapter` forces `LocalGitAdapter` to implement remote PR commenting and check-run endpoints that have no valid semantics locally.
*   **Consolidated Fix**: Split `IVCSAdapter` into two clean interfaces:
    1.  `IVCSDiffProvider`: Read-only diff and file retrieval (`getDiff`, `getFileContent`), implemented locally by `LocalGitProvider` (subprocess) and remotely by CI providers.
    2.  `IPRGovernanceReporter`: Remote PR commenting, line annotations, and commit checks (`postStickySummary`, `createAnnotations`, `setCommitStatus`), instantiated exclusively in CI runner mode (`insight check`).
*   **Traceability**: Zoom Out Finding 4, Critic Finding 2, Intermediate Zoom Out Finding 5.

#### Task 6: Resolve Circular Plan Hashing Scope & Discard Unviable HMAC
*   **Problem**: Including mutable frontmatter in `plan_hash` causes circular hash invalidation upon sign-off, and requiring HMAC introduces unnecessary secret-distribution overhead.
*   **Consolidated Fix**: `plan_hash` computes standard SHA-256 exclusively over the normalized Markdown body (excluding frontmatter). Store all mutable approval state in `manifest.json`. Discard HMAC in favor of Git-native commit-bound SHA-256 digests (`spec_hash`, `plan_hash`, `commit_sha`, `approved_by`).
*   **Traceability**: Comprehension Finding 7, Critic Finding 3, Intermediate Zoom Out Finding 3.

#### Task 7: Complete Build, Lint, and CLI Packaging Configurations
*   **Problem**: Missing configuration manifests (`vitest.config.ts`, `eslint.config.js`, `.prettierrc`, `.insightignore`); `tsc --noEmit` build contradiction; missing CLI `bin` mapping.
*   **Consolidated Fix**: Add missing configuration manifests to target files. Configure build script to use `tsup` or `tsc` emitting to `dist/cli/index.js`, separate type-checking into `npm run typecheck`, add `#!/usr/bin/env node` shebang, and declare `"bin": { "insight": "./dist/cli/index.js" }` in `package.json`.
*   **Traceability**: Readiness Finding 1, 2, 11.

---

### 🟡 Major Remediation Tasks

#### Task 8: Prune Cloud Storage Drivers & Adopt Zero-Dependency Diff Caching
*   **Problem**: Introducing cloud storage SDKs (S3/GCS) to offload >500KB diffs creates unnecessary infrastructure bloat for an MVP.
*   **Consolidated Fix**: Cache diff traces exceeding 500KB in local `.insight/.cache/diffs/<sha256>.patch` (gitignored), referencing their hash in `manifest.json`. In remote CI, leverage native CI build artifact upload primitives (`actions/upload-artifact` or GitLab job artifacts).
*   **Traceability**: Zoom Out Finding 6, Intermediate Zoom Out Finding 2.

#### Task 9: Reinstate Dual-Mode Auditing (Historical Compliance vs. Current Parity)
*   **Problem**: `concepts_brief.md` mandated dual-mode auditing, but `standards_version` was left as dead metadata in `design_draft.md`.
*   **Consolidated Fix**: Implement dual-mode checks in `StatelessAuditor`: evaluate diffs against pinned capsule standards (`standards_version: "2.1.0"`) as 🔴 Blockers, and evaluate against repository HEAD standards (`.insight/standards/`) as 🟡 Major drift advisories.
*   **Traceability**: Zoom Out Finding 3.

#### Task 10: Complete State Machine Recovery Transitions & Frontmatter Alignment
*   **Problem**: Mermaid state diagram omits recovery branches (`insight patch reject`, sign-off rejection) and mismatches frontmatter status enum values.
*   **Consolidated Fix**: Add `PATCH_PROPOSED --> AUDIT_BLOCKED: insight patch reject` and `PLAN_PENDING_APPROVAL --> PLAN_REVISE: sign-off rejected`. Unify frontmatter status enum: `draft | pending_approval | approved | superseded`.
*   **Traceability**: Critic Finding 4.

#### Task 11: Formalize Hierarchical Offline Jira Credential Resolution
*   **Problem**: Storing Jira tokens offline without repository exposure was left unresolved in Open Question 1.
*   **Consolidated Fix**: Define resolution precedence: (1) `INSIGHT_JIRA_TOKEN` environment variable, (2) user-level config `~/.insight/credentials` (file mode `0600`), (3) interactive terminal prompt on first execution. Prohibit committing credentials in repository config.
*   **Traceability**: Zoom Out Finding 7, Critic Finding 5.

#### Task 12: Expand Test Plan to Cover Critical Unchecked Modules
*   **Problem**: Only 5 test files for 25 source files leaves critical modules untested, making the 85% branch coverage target unachievable.
*   **Consolidated Fix**: Add unit test targets: `diff_chunker.test.ts`, `consensus_gater.test.ts`, `synthesizer.test.ts`, `config_schema.test.ts`, and `vcs_adapters.test.ts`.
*   **Traceability**: Readiness Finding 6.

#### Task 13: Add Pre-Flight Secret Scrubber to Implementation Files
*   **Problem**: Non-functional requirements mandated regex/AST secret scrubbing, but no corresponding implementation files existed.
*   **Consolidated Fix**: Add `src/security/secret_scrubber.ts` and `tests/unit/secret_scrubber.test.ts` to target files.
*   **Traceability**: Comprehension Finding 6.

#### Task 14: Deterministic Feature-ID Resolution
*   **Problem**: Inconsistent mapping between Git branch names, Jira keys, and capsule folder names.
*   **Consolidated Fix**: Formalize resolution precedence: explicit `--feature-id <id>` flag -> normalized Jira ticket key (e.g., `proj-102-order-stream`) -> sanitized Git branch basename. Validate against kebab-case regex `^[a-z0-9]+(-[a-z0-9]+)*$`.
*   **Traceability**: Comprehension Finding 8, Zoom Out Finding 8.

#### Task 15: Cross-Platform AST Parser via `web-tree-sitter` (WASM)
*   **Problem**: Native C/C++ node-gyp Tree-sitter bindings frequently break in cross-platform developer and CI environments.
*   **Consolidated Fix**: Target `web-tree-sitter` with pre-compiled WASM grammars (`tree-sitter-typescript.wasm`, `tree-sitter-python.wasm`) to guarantee zero-build-failure installation across Windows, Linux, and macOS.
*   **Traceability**: Readiness Finding 7.

#### Task 16: Structure Target Files into Topologically Phased Milestones
*   **Problem**: Target files listed flatly without implementation dependency ordering.
*   **Consolidated Fix**: Group implementation into 5 sequential phases: Phase 1 (Foundation & Schemas), Phase 2 (Ingestion & AST Slicing), Phase 3 (Orchestration & Audit), Phase 4 (CLI & Adapters), and Phase 5 (Verification & Packaging).
*   **Traceability**: Readiness Finding 8.

#### Task 17: Objective Arbitration Rules for Consensus Challenge Gater
*   **Problem**: Automatically discarding or demoting blockers on negative challenger verdicts risks false negatives for critical bugs.
*   **Consolidated Fix**: Require deterministic AST evidence to disprove a blocker. If the challenger cannot conclusively disprove the issue ($< 85\%$ confidence), flag as `Needs Human Verification` in the report rather than silently discarding.
*   **Traceability**: Critic Finding 8, Intermediate Zoom Out Finding 8.

---

### 🟢 Nit Cleanup Tasks

*   **Task 18**: Declare `bitbucket` SDK dependency or document pure Axios REST usage in `package.json` (Readiness Finding 9).
*   **Task 19**: Standardize patch artifact nomenclature: `plan.patch.md` for living micro-patches, `diff-audit.patch` for diff captures (Readiness Finding 10).
*   **Task 20**: Add shebang `#!/usr/bin/env node` to `src/cli/index.ts` documentation (Readiness Finding 11).
*   **Task 21**: Replace colloquial label `"Edit / Re-grill"` with `"Update Spec / Re-synthesize"` (Critic Finding 10).
*   **Task 22**: Resolve Open Question 2 by cross-referencing established 4,000-token chunk and 500KB patch limits (Critic Finding 12).
*   **Task 23**: Add Observability & Structured Logging section (`--verbose`, JSON log format) to Non-Functional Requirements (Critic Finding 11).
*   **Task 24**: Define explicit TypeScript interfaces for `pre-validation.json` and `spec.md` (Critic Finding 6).
*   **Task 25**: Clarify multi-language support roadmap in Section 1 (Comprehension Finding 10).
*   **Task 26**: Replace typo "Stretches" with "Enriches" in Section 2.B (Comprehension Finding 12).

---

## 3. Traceability Matrix

| Consolidated Task | Stage 5 (Zoom Out) | Stage 6 (Comprehension) | Stage 7 (Critic) | Stage 8 (Inter. Zoom Out) | Stage 9 (Readiness) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Task 1: Micro-Patch Governance Gating** | Finding 1 | — | Finding 1 | Finding 4 | — |
| **Task 2: Local-First Sign-Off / Stateless CI** | Finding 2 | Finding 4 | Finding 7 | Finding 1 | — |
| **Task 3: Purge Metaphors / `ILLMClient`** | — | Finding 1, 3 | Finding 9 | Finding 6 | Finding 3 |
| **Task 4: `insight init` & Bootstrap Generator**| Finding 5 | Finding 2 | — | Finding 7 | Finding 4 |
| **Task 5: Segregate `IVCSAdapter`** | Finding 4 | — | Finding 2 | Finding 5 | — |
| **Task 6: Body-Only Plan Hashing (No HMAC)** | — | Finding 7 | Finding 3 | Finding 3 | — |
| **Task 7: Build Configs & Binary Target** | — | — | — | — | Finding 1, 2 |
| **Task 8: Zero-Dependency Diff Caching** | Finding 6 | — | — | Finding 2 | — |
| **Task 9: Dual-Mode Audit Execution** | Finding 3 | — | — | — | — |
| **Task 10: State Machine Recovery Edges** | — | — | Finding 4 | — | — |
| **Task 11: Local Jira Credential Hierarchy** | Finding 7 | — | Finding 5 | — | — |
| **Task 12: Expanded Unit Test Suite** | — | — | — | — | Finding 6 |
| **Task 13: Pre-Flight Secret Scrubber** | — | Finding 6 | — | — | — |
| **Task 14: Deterministic Feature-ID** | Finding 8 | Finding 8 | — | — | — |
| **Task 15: Cross-Platform `web-tree-sitter`** | — | — | — | — | Finding 7 |
| **Task 16: Phased Implementation Milestones** | — | — | — | — | Finding 8 |
| **Task 17: Objective Challenge Arbitration** | — | — | Finding 8 | Finding 8 | — |
| **Tasks 18–26: Nit Cleanup Items** | — | Finding 10, 12 | Finding 6, 10-12 | — | Finding 9-11 |

---

## 4. Next Steps
Review the consolidated findings in this report. To apply these remediations to `design_draft.md` and publish the updated design document, run `/egm-resolve consolidated_review_report.md`.
