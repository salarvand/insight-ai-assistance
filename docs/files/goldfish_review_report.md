# Goldfish Annotated Review Report

**Target:** `docs/designs/insight_governance_platform.md` (`Lines 1-468`)

## Prioritized Findings & AI Suggestions

### Issue 1: Living Micro-Patch Workflow Permits Governance Sign-Off Bypass [egm-design / egm-inventive-catalyst] - Severity: Blocker
*   **Affected Scope:** [Lines 32, 165-168, 245-247, 340-343](docs/designs/insight_governance_platform.md#L32-L343) (Section 2.E & `src/cli/commands/patch.ts`)
*   **Discrepancy Description:** `insight patch accept <feature-id>` merges `.insight/features/<feature-id>/plan.patch.md` into `plan.md` and updates `manifest.json` without invalidating existing approvals, allowing unreviewed modifications to core requirements or architectural invariants.
*   **Rationale:** Contractual modifications must never bypass peer review or pre-validation.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Enforce structural AST boundary parsing on patches. Changes to contractual sections (`## 1. Requirements Matrix`, `## 4. Architectural Invariants`) must revert plan status to `in_review` and mandate re-running pre-validation and user sign-off. Changes to non-contractual targets (`## 2. In-Scope Modules`) merge automatically with an audit entry in `manifest.json.applied_patches`.
*   ***Proposed Edit:***
    *   Location: Section 2.E & Target File 7 (`src/cli/commands/patch.ts`)
    *   Change: Update Section 2.E and `src/cli/commands/patch.ts` to document contractual vs. non-contractual patch categorization and automated status invalidation.

---

### Issue 2: Unviable Remote CI Plan Approval Workflow & Missing Branch Write-Back [egm-zoom-out / egm-comprehension] - Severity: Blocker
*   **Affected Scope:** [Lines 60-65, 344-347](docs/designs/insight_governance_platform.md#L60-L347) (CUJ 3 & `src/cli/commands/check.ts`)
*   **Discrepancy Description:** CUJ 3 specifies that CI posts a plan draft to PR and waits synchronously for `/insight approve`. Ephemeral CI runners timeout, have read-only check permissions, and lack Git write-back infrastructure.
*   **Rationale:** Complex webhook daemons and Git write-back bots introduce severe YAGNI bloat.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Mandate a Local-First Pre-Commit Sign-Off model: feature plan generation (`insight plan`) and approval (`insight approve`) must be performed locally and committed directly into the feature branch. Remote CI (`insight check`) acts strictly as a stateless, read-only gating check verifying the existence, cryptographic hashes, and diff conformance of the committed capsule. If unapproved or missing, CI fails immediately with actionable instructions ("Run `insight plan && insight approve <id>` locally and push").
*   ***Proposed Edit:***
    *   Location: CUJ 3 (Lines 60–65) & Target File 8 (`src/cli/commands/check.ts`)
    *   Change: Rewrite CUJ 3 and `src/cli/commands/check.ts` to reflect the stateless, local-first gating model.

---

### Issue 3: Purge Leaked Framework Metaphors & Introduce Vendor-Neutral `ILLMClient` [egm-comprehension / egm-structural / egm-codebase-details] - Severity: Blocker
*   **Affected Scope:** [Lines 86, 238, 318, 330, 372-379, 404, 466-468](docs/designs/insight_governance_platform.md#L86-L468)
*   **Discrepancy Description:** Leaked internal framework terms (`ElephantSynthesizer`, `GoldfishSwarm`, `EGM`, `Re-grill`) violate the unbranded product identity requirement, and direct runtime coupling to `@antigravity/sdk` lacks standard model credential schemas.
*   **Rationale:** The platform must present a clean, proprietary product identity with vendor-neutral LLM configurations.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Rename all internal components to domain-aligned terms (`PlanSynthesisCoordinator`, `StatelessAuditSwarm`, `PreValidationDispatcher`). Replace `@antigravity/sdk` with a clean `ILLMClient` interface supporting standard environment variables (`OPENAI_API_KEY`, `ANTHROPIC_API_KEY`, `INSIGHT_LLM_ENDPOINT`) and an LLM configuration block in `.insight/config.json`.
*   ***Proposed Edit:***
    *   Location: Architecture diagrams, Subsystem sections, and Target Files 1, 4, 15, 16, 23
    *   Change: Replace framework nomenclature and coupling with `ILLMClient` and domain naming.

---

### Issue 4: Missing Repository Scaffolding & Bootstrap Generator (`insight init`) [egm-comprehension / egm-zoom-out / egm-implementation-readiness] - Severity: Blocker
*   **Affected Scope:** [Lines 81-83, 127-130, 324-347](docs/designs/insight_governance_platform.md#L81-L347)
*   **Discrepancy Description:** The codebase comprehension engine assumes pre-computed `.insight/bootstrap/` maps exist, but no command or handler exists to generate or refresh them.
*   **Rationale:** The platform cannot be adopted in an existing repository without an initialization mechanism.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Add `src/cli/commands/init.ts` (`insight init` / `insight bootstrap`) and `src/comprehension/bootstrap_generator.ts`. The command statically scans repository modules via Tree-sitter and generates `.insight/bootstrap/repository-map.json` and `component-boundaries.md`.
*   ***Proposed Edit:***
    *   Location: CLI command list and Target Files list
    *   Change: Add `insight init` to Section 2.A and add target files `src/cli/commands/init.ts` and `src/comprehension/bootstrap_generator.ts`.

---

### Issue 5: Interface Segregation: Split `IVCSAdapter` into Diff Provider and PR Notifier [egm-zoom-out / egm-design] - Severity: Blocker
*   **Affected Scope:** [Lines 141-155, 380-387](docs/designs/insight_governance_platform.md#L141-L387)
*   **Discrepancy Description:** `IVCSAdapter` forces `LocalGitAdapter` to implement remote PR commenting, line annotations, and check-run endpoints that have no valid semantics locally.
*   **Rationale:** Violates Interface Segregation and Liskov Substitution Principles.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Split `IVCSAdapter` into two clean interfaces: `IVCSDiffProvider` (pure diff and file content retrieval supported locally and remotely) and `IPRGovernanceReporter` (remote-only comment, thread, and commit status operations).
*   ***Proposed Edit:***
    *   Location: Section 2.C & Target Files 17–21
    *   Change: Replace `IVCSAdapter` with `IVCSDiffProvider` and `IPRGovernanceReporter`.

---

### Issue 6: Resolve Circular Plan Hashing Scope & Discard Unviable HMAC [egm-structural / egm-comprehension / egm-zoom-out] - Severity: Blocker
*   **Affected Scope:** [Lines 173-186, 210-226, 295](docs/designs/insight_governance_platform.md#L173-L295)
*   **Discrepancy Description:** Mutating frontmatter during approval modifies the hash of the plan if frontmatter is included in `plan_hash`, and requiring HMAC introduces secret-distribution complexity across local machines.
*   **Rationale:** Hash calculations must be idempotent and tamper-evident without shared secrets.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** `plan_hash` computes standard SHA-256 exclusively over the normalized Markdown body (excluding frontmatter). Store all mutable approval metadata in `manifest.json`. Discard HMAC in favor of Git-native commit-bound SHA-256 digests (`spec_hash`, `plan_hash`, `commit_sha`, `approved_by`).
*   ***Proposed Edit:***
    *   Location: Section 3.A, 3.B, and Security NFR
    *   Change: Define body-only hashing scope and replace HMAC references with standard SHA-256.

---

### Issue 7: Complete Build, Lint, and CLI Packaging Configurations [egm-implementation-readiness / egm-codebase-details] - Severity: Blocker
*   **Affected Scope:** [Lines 316-327, 440-445](docs/designs/insight_governance_platform.md#L316-L445)
*   **Discrepancy Description:** Missing configuration manifests (`vitest.config.ts`, `eslint.config.js`, `.prettierrc`, `.insightignore`); `tsc --noEmit` build contradiction; missing CLI `bin` mapping.
*   **Rationale:** An implementer cannot build, test, or distribute the CLI without valid build and config manifests.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Add configuration manifests to Target Files. Configure build script to use `tsup` or `tsc` emitting to `dist/cli/index.js`, separate type-checking into `npm run typecheck`, add `#!/usr/bin/env node` shebang, and declare `"bin": { "insight": "./dist/cli/index.js" }` in `package.json`.
*   ***Proposed Edit:</a>
    *   Location: Target Files 1–3 and Verification Plan
    *   Change: Update `package.json`, `tsconfig.json`, `src/cli/index.ts`, and verification commands.

---

### Issue 8: Prune Cloud Storage Drivers & Adopt Zero-Dependency Diff Caching [egm-zoom-out / egm-inventive-catalyst] - Severity: Major
*   **Affected Scope:** [Lines 270-275](docs/designs/insight_governance_platform.md#L270-L275) (Alternative C)
*   **Discrepancy Description:** Introducing cloud storage SDKs (S3/GCS) to offload >500KB diffs creates unnecessary operational overhead and third-party dependencies for an MVP.
*   **Rationale:** Adhere to zero-external-dependency self-contained CLI principles.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Cache diff traces exceeding 500KB in local `.insight/.cache/diffs/<sha256>.patch` (gitignored), referencing their hash in `manifest.json`. In remote CI, leverage native CI build artifact upload primitives (`actions/upload-artifact` or GitLab job artifacts).
*   ***Proposed Edit:***
    *   Location: Alternative C & Section 3.B
    *   Change: Update diff offloading mechanism to local cache and native CI artifact upload.

---

### Issue 9: Reinstate Dual-Mode Auditing (Historical Compliance vs. Current Parity) [egm-inventive-catalyst / egm-zoom-out] - Severity: Major
*   **Affected Scope:** [Lines 157-164, 178, 404-407](docs/designs/insight_governance_platform.md#L157-L407)
*   **Discrepancy Description:** `standards_version` in `plan.md` was left as dead metadata without dual-mode audit evaluation.
*   **Rationale:** Prevents central standard evolutions from breaking historical feature compliance while catching baseline drift.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Implement dual-mode checks in `StatelessAuditor`: evaluate diffs against pinned capsule standards (`standards_version: "2.1.0"`) as 🔴 Blockers, and evaluate against repository HEAD standards (`.insight/standards/`) as 🟡 Major drift advisories.
*   ***Proposed Edit:***
    *   Location: Section 2.D & Target File 23
    *   Change: Detail dual-mode audit execution logic in `StatelessAuditSwarm`.

---

### Issue 10: Complete State Machine Recovery Transitions & Frontmatter Alignment [egm-structural] - Severity: Major
*   **Affected Scope:** [Lines 181, 232-251](docs/designs/insight_governance_platform.md#L181-L251)
*   **Discrepancy Description:** The Mermaid state diagram omits recovery branches (`insight patch reject`, sign-off rejection) and mismatches frontmatter status enum values.
*   **Rationale:** State machine must be deterministic and deadlock-free.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Add `PATCH_PROPOSED --> AUDIT_BLOCKED: insight patch reject` and `PLAN_PENDING_APPROVAL --> PLAN_REVISE: sign-off rejected`. Unify frontmatter status enum: `draft | pending_approval | approved | superseded`.
*   ***Proposed Edit:***
    *   Location: Section 3.A & Section 4 State Machine
    *   Change: Add missing edges and align status enum strings.

---

### Issue 11: Formalize Hierarchical Offline Jira Credential Resolution [egm-zoom-out / egm-design] - Severity: Major
*   **Affected Scope:** [Lines 42-43, 124-126](docs/designs/insight_governance_platform.md#L42-L126)
*   **Discrepancy Description:** Storing Jira tokens offline without repository exposure was left unresolved in Open Question 1.
*   **Rationale:** Developers require secure local credential resolution without credential commits.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Resolve Open Question 1 by defining resolution precedence: (1) `INSIGHT_JIRA_TOKEN` environment variable, (2) user-level config `~/.insight/credentials` (file mode `0600`), (3) interactive terminal prompt on first execution. Prohibit committing credentials in repository config.
*   ***Proposed Edit:***
    *   Location: Open Question 1 and Section 2.A
    *   Change: Answer Open Question 1 and specify credential hierarchy.

---

### Issue 12: Expand Test Plan to Cover Critical Unchecked Modules [egm-implementation-readiness] - Severity: Major
*   **Affected Scope:** [Lines 416-435, 447-451](docs/designs/insight_governance_platform.md#L416-L451)
*   **Discrepancy Description:** Only 5 test files for 25 source files leaves critical modules untested, making the 85% branch coverage target unachievable.
*   **Rationale:** 85% coverage requires explicit test targets for core domain engines.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Add unit test targets: `diff_chunker.test.ts`, `consensus_gater.test.ts`, `synthesizer.test.ts`, `config_schema.test.ts`, and `vcs_adapters.test.ts`.
*   ***Proposed Edit:***
    *   Location: Target Files list (under `tests/unit/`)
    *   Change: Enumerate the 5 missing test targets.

---

### Issue 13: Add Pre-Flight Secret Scrubber to Implementation Files [egm-comprehension] - Severity: Major
*   **Affected Scope:** [Line 294](docs/designs/insight_governance_platform.md#L294) vs. Target Files
*   **Discrepancy Description:** Non-functional requirements mandated regex/AST secret scrubbing, but no corresponding implementation files existed.
*   **Rationale:** Security controls must be backed by concrete file implementations.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Add `src/security/secret_scrubber.ts` and `tests/unit/secret_scrubber.test.ts` to target files.
*   ***Proposed Edit:***
    *   Location: Target Files list
    *   Change: Add `src/security/secret_scrubber.ts` and corresponding unit test.

---

### Issue 14: Deterministic Feature-ID Resolution [egm-comprehension / egm-zoom-out] - Severity: Major
*   **Affected Scope:** [Lines 50-53, 177](docs/designs/insight_governance_platform.md#L50-L177)
*   **Discrepancy Description:** Inconsistent mapping between Git branch names, Jira keys, and capsule folder names.
*   **Rationale:** Eliminates filesystem collisions and platform-dependent casing issues.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Formalize resolution precedence: explicit `--feature-id <id>` flag -> normalized Jira ticket key (e.g., `proj-102-order-stream`) -> sanitized Git branch basename. Validate against kebab-case regex `^[a-z0-9]+(-[a-z0-9]+)*$`.
*   ***Proposed Edit:***
    *   Location: CUJ 1 and Section 3.A
    *   Change: Define feature-id resolution precedence and regex constraint.

---

### Issue 15: Cross-Platform AST Parser via `web-tree-sitter` (WASM) [egm-codebase-details] - Severity: Major
*   **Affected Scope:** [Lines 318, 369-371](docs/designs/insight_governance_platform.md#L318-L371)
*   **Discrepancy Description:** Native C/C++ node-gyp Tree-sitter bindings frequently break in cross-platform developer and CI environments.
*   **Rationale:** The CLI must install reliably across Windows, Linux, and macOS without native toolchain prerequisites.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Target `web-tree-sitter` with pre-compiled WASM grammars (`tree-sitter-typescript.wasm`, `tree-sitter-python.wasm`) to guarantee zero-build-failure installation.
*   ***Proposed Edit:***
    *   Location: Target Files 1 and 14
    *   Change: Replace native tree-sitter packages with `web-tree-sitter` WASM grammars.

---

### Issue 16: Structure Target Files into Topologically Phased Milestones [egm-implementation-readiness] - Severity: Major
*   **Affected Scope:** [Lines 314-436](docs/designs/insight_governance_platform.md#L314-L436)
*   **Discrepancy Description:** Target files listed flatly without implementation dependency ordering.
*   **Rationale:** Engineers and coding agents require a structured milestone roadmap to implement components without dependency deadlocks.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Group implementation into 5 sequential phases: Phase 1 (Foundation & Schemas), Phase 2 (Ingestion & AST Slicing), Phase 3 (Orchestration & Audit), Phase 4 (CLI & Adapters), and Phase 5 (Verification & Packaging).
*   ***Proposed Edit:***
    *   Location: Detailed Implementation Plan
    *   Change: Reorganize file targets into numbered milestone phases.

---

### Issue 17: Objective Arbitration Rules for Consensus Challenge Gater [egm-design / egm-zoom-out] - Severity: Major
*   **Affected Scope:** [Lines 108-109, 163-164](docs/designs/insight_governance_platform.md#L108-L164)
*   **Discrepancy Description:** Automatically discarding or demoting blockers on negative challenger verdicts risks false negatives for critical bugs.
*   **Rationale:** High-risk issues must have transparent, objective evidence before demotion.
*   ***AI Suggestion:*** PROPOSE FIX
*   ***Justification:*** Require deterministic AST evidence to disprove a blocker. If the challenger cannot conclusively disprove the issue ($< 85\%$ confidence), flag as `Needs Human Verification` in the report rather than silently discarding.
*   ***Proposed Edit:***
    *   Location: Section 2.D & Target File 24
    *   Change: Add objective evidence requirements and human escalation flag.

---

### Issues 18–26: Nit Cleanup Items [All Reviewers] - Severity: Nit
*   **AI Suggestion:** PROPOSE FIX
*   **Justification:** Complete formatting, shebang, and terminology cleanup across the document.
*   **Proposed Edits:**
    *   Issue 18: Declare `bitbucket` SDK or pure Axios note in `package.json`.
    *   Issue 19: Standardize on `plan.patch.md` for living micro-patches and `diff-audit.patch` for diff captures.
    *   Issue 20: Add shebang `#!/usr/bin/env node` to `src/cli/index.ts`.
    *   Issue 21: Replace colloquial label `"Edit / Re-grill"` with `"Update Spec / Re-synthesize"`.
    *   Issue 22: Resolve Open Question 2 by cross-referencing established 4,000-token chunk and 500KB patch limits.
    *   Issue 23: Add Observability & Structured Logging section (`--verbose`, JSON log format) to Non-Functional Requirements.
    *   Issue 24: Define explicit TypeScript interfaces for `pre-validation.json` and `spec.md`.
    *   Issue 25: Clarify multi-language support roadmap in Section 1.
    *   Issue 26: Replace typo "Stretches" with "Enriches" in Section 2.B.
