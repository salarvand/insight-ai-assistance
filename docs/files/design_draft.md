# Insight: Autonomous Code Governance & Specification Lifecycle Platform

*   **Author:** salarvand
*   **Status:** Draft
*   **Date:** 2026-11-20

--------------------------------------------------------------------------------

## Overview

Insight is an environment-agnostic code governance and review platform operating under an exclusive, unbranded product identity. It bridges the gap between high-level business specifications and low-level code implementations across local developer workstations (`insight` CLI) and remote version control environments (GitHub Actions, GitLab CI, Bitbucket Pipelines). 

The platform organizes all governance assets into a standardized root directory (`.insight/`). Prior to code changes or PR reviews, Insight leverages deep codebase comprehension and repository bootstrap maps (`.insight/bootstrap/`) alongside external specifications (Jira REST API, local specification markdown files, or project doc directories) to synthesize a grounded, inspectable implementation plan (`.insight/features/<feature-id>/plan.md`). This plan undergoes multi-lens pre-validation and requires explicit developer sign-off before code diffs are evaluated against it.

## The Problem

Current automated code review tools operate in a vacuum:
1. **Lack of Specification Grounding**: Generic LLM review bots evaluate diffs without understanding the authoritative business requirements or acceptance criteria, generating noisy, subjective, and hallucinated comments.
2. **Late-Stage Architectural Drift**: Developers discover architectural mismatches and unapproved deviations only after writing hundreds of lines of code and opening a pull request, resulting in high sunk-cost friction, review churn, and delayed delivery.
3. **Absence of Traceable Historical Memory**: Teams lack an immutable, repository-native record linking Jira tickets, approved technical plans, and verified code diffs for compliance audits and subsequent feature development.

Insight solves this by shifting governance left: establishing a machine-validated, human-approved implementation plan contract before diff review, and enforcing compliance through stateless multi-lens audit reviewers.

## Goals

*   Establish an environment-agnostic governance workflow operating identically on local developer terminals and remote CI/CD pipelines.
*   Enforce a mandatory two-phase lifecycle: (1) Grounded plan synthesis with explicit user sign-off, followed by (2) Diff-to-plan divergence auditing.
*   Ingest heterogeneous requirement sources (Jira REST API, local markdown specs, workspace doc folders) into a normalized specification model.
*   Persist all governance assets in an unbranded, structured repository layout (`.insight/`) partitioned into central baselines (`architecture/`, `standards/`, `bootstrap/`) and dedicated per-feature capsules (`features/<feature-id>/`).
*   Pre-validate draft implementation plans using multi-lens evaluation (readiness, symbol compatibility, architecture) prior to sign-off.
*   Eliminate review alert fatigue by categorizing findings into 🔴 Blocker, 🟡 Major, and 🟢 Nit, consolidating PR feedback into a single sticky comment with inline annotations reserved strictly for blockers.
*   Provide a Living Micro-Patch mechanism (`plan.patch.md`) to accommodate legitimate implementation drift without restarting full review cycles.

## Non-Goals

*   Replacing standard AST syntax linters and code formatters (e.g., Prettier, Black, ESLint, Ruff).
*   Autonomous, unsupervised merging of pull requests or direct git pushes to protected branches.
*   Full AST compilation replacing language server protocols (LSP) or compiler diagnostic engines.
*   Dynamic runtime penetration testing or sandboxed binary execution.

## Open Questions

*   **Question 1**: How should the `insight` CLI store offline Jira authentication tokens across local development machines without exposing credentials in repository files?
*   **Question 2**: What is the maximum diff size threshold before local git diff analysis is automatically offloaded to a background task or compressed patch bundle?

## Critical User Journeys (CUJs)

### CUJ 1: Local Feature Specification & Plan Sign-Off

*   **Given**: A developer begins working on a new Jira issue `PROJ-102` on a clean local branch `feature/order-stream`.
*   **When**: The developer runs `insight plan --jira PROJ-102` (or `insight plan --from ./docs/specs/orders.md`).
*   **Then**: Insight reads `.insight/bootstrap/` repository maps, ingests the Jira AC, runs multi-lens pre-validation, and writes `.insight/features/order-stream/plan.md`. The developer reviews the plan and signs off via `insight approve order-stream`, generating an integrity signature in `manifest.json`.

### CUJ 2: Local Pre-Commit / Pre-Push Diff Verification

*   **Given**: The developer has implemented code changes for `order-stream` on their local branch against the approved `plan.md`.
*   **When**: The developer runs `insight audit order-stream` prior to pushing.
*   **Then**: Insight executes stateless multi-lens diff audits comparing the working tree diff against `plan.md` tokens and `.insight/standards/`. Any 🔴 Blockers are reported in the terminal with actionable fixes, while passing runs confirm merge readiness.

### CUJ 3: Remote Pull Request Governance & CI Gating

*   **Given**: A pull request is opened on GitHub/GitLab without a signed-off `plan.md` in the feature capsule.
*   **When**: The CI pipeline executes the `insight check` action.
*   **Then**: The CI check enters a failing/pending state (`insight/governance: sign-off required`), posts a sticky comment with the synthesized plan draft, and waits for authorized reviewer sign-off via PR comment `/insight approve` before permitting merge.


--------------------------------------------------------------------------------

## Technical Plan (Architecture)

### 1. High-Level System Architecture

Insight follows a modular, pipeline-oriented architecture designed to operate identically in local terminal environments and remote CI/CD workers.

```mermaid
flowchart TD
    subgraph Ingestion ["1. Ingestion & Grounding Layer"]
        A1["Jira REST API v3"] --> B["Requirements Ingestion Engine"]
        A2["Local Markdown Specs"] --> B
        A3["Docs / Project Specs"] --> B
        C1[".insight/bootstrap/ Codebase Maps"] --> D["Codebase Comprehension Engine"]
        C2["Local AST & Symbol Extractor"] --> D
    end

    subgraph Planning ["2. Grounded Plan Synthesis & Pre-Validation"]
        B --> E["Elephant Plan Synthesizer"]
        D --> E
        E --> F["Confidence-Gated Alignment Prober"]
        F --> G["Draft plan.md"]
        G --> H["Multi-Lens Pre-Validation Swarm"]
        H --> I["Approval Gate (CLI / PR Comment)"]
        I --> J[".insight/features/<id>/plan.md + manifest.json"]
    end

    subgraph DiffIngestion ["3. Diff Ingestion & Partitioning"]
        K1["Local Git CLI"] --> L["VCS Abstraction Layer (IVCSAdapter)"]
        K2["GitHub / GitLab / Bitbucket API"] --> L
        L --> M["Semantic Diff Chunker & AST Filter"]
    end

    subgraph Auditing ["4. Multi-Lens Audit Swarm"]
        J --> N["Audit Dispatcher"]
        M --> N
        N --> O1["Spec Conformance Auditor"]
        N --> O2["Architecture Boundaries Auditor"]
        N --> O3["Security & Secrets Auditor"]
        N --> O4["Clean Code Guidelines Auditor"]
        O1 & O2 & O3 & O4 --> P["Consensus Challenge Gater (Disprove Blockers)"]
    end

    subgraph Output ["5. Synthesis & Reporting"]
        P --> Q["Synthesizer Engine"]
        Q --> R1["Terminal CLI Report"]
        Q --> R2["VCS Sticky PR Comment & Annotations"]
        Q --> R3["Living Micro-Patch (plan.patch.md)"]
    end
```

---

### 2. Core Subsystems & Component Contracts

#### A. Ingestion & Codebase Comprehension Subsystem
*   **`IRequirementsProvider`**: Polymorphic interface normalizing external specifications into an abstract requirements tree (`NormalizedRequirement[]` containing `id`, `title`, `acceptance_criteria`, `source_ref`).
    *   `JiraRestProvider`: Authenticates via API token/OAuth, queries issue keys (`/rest/api/3/issue/{key}`), and normalizes description and custom AC fields.
    *   `MarkdownSpecProvider`: Parses local markdown files, converting Gherkin blocks and markdown lists into requirement nodes.
*   **`IBootstrapReader` & `SymbolGraphSlicer`**:
    *   Reads pre-computed `.insight/bootstrap/repository-map.json` and `component-boundaries.md` to identify module boundaries without global AST reparsing.
    *   Computes a bounded 2-hop symbol graph slice around targeted files, extracting imported interfaces, service signatures, and dependency injection tokens.

#### B. Plan Synthesis & Pre-Validation Subsystem
*   **`PlanSynthesizer`**: Matches requirement tokens against codebase symbol slices, drafting `.insight/features/<feature-id>/plan.md`.
*   **`ConfidenceGatedProber`**: Calculates an Alignment Confidence Score ($0 \le S \le 100$). If ambiguity is detected or high architectural blast radius exists ($S < 90$), prompts interactive clarification questions before freezing the draft.
*   **`PreValidationSwarm`**: Dispatches 3 parallel stateless evaluation lenses:
    *   `ImplementationReadinessLens`: Verifies test plans, prerequisite migrations, and edge-case coverage.
    *   `CodebaseDetailsLens`: Verifies symbol existence, parameter signatures, and disk path validity.
    *   `StructuralDesignLens`: Audits layer encapsulation and design pattern conformance.
*   **`ApprovalManager`**: Stretches the sealed plan with frontmatter metadata (`spec_hash`, `approved_by`, `status: approved`) and writes `.insight/features/<feature-id>/manifest.json`.

#### C. Multi-VCS & Diff Partitioning Subsystem
*   **`IVCSAdapter`**: Unified interface abstracting Git operations:
    ```typescript
    interface IVCSAdapter {
      getDiff(baseRef: string, headRef: string): Promise<RawDiff>;
      getFileContent(ref: string, path: string): Promise<string>;
      postStickySummary(comment: StickyCommentPayload): Promise<void>;
      createInlineAnnotations(annotations: CodeAnnotation[]): Promise<void>;
      setCommitStatus(status: CommitStatusPayload): Promise<void>;
    }
    ```
    *   `LocalGitAdapter`: Wraps native git CLI commands (`git diff`, `git rev-parse`).
    *   `GitHubAdapter`: Uses `@octokit/rest` and GitHub Checks API.
    *   `GitLabAdapter`: Uses `@gitbeaker/rest` for Merge Request Discussions.
    *   `BitbucketAdapter`: Uses Bitbucket Cloud REST API 2.0.
*   **`DiffChunker`**: Slices multi-file diffs into semantic AST blocks (classes/methods) bounded by token limits ($\le 4,000$ tokens per chunk), automatically ignoring vendor files, lockfiles, and assets specified in `.insightignore`.

#### D. Stateless Multi-Lens Audit Swarm & Consensus Gating
*   **`StatelessAuditor`**: Each auditor receives strictly bounded, isolated inputs: `(DiffChunk, PlanSlice, StandardsSlice)`. No cross-auditor memory is maintained.
    *   `SpecComplianceAuditor`: Detects unfulfilled requirements (planned but missing) and scope creep (coded but unplanned).
    *   `ArchitectureAuditor`: Verifies imports against `.insight/architecture/boundaries.json` and architectural baselines.
    *   `SecurityAuditor`: Checks for secret leakage, SQL injection, insecure deserialization, and unvalidated inputs.
    *   `CleanCodeAuditor`: Audits against `.insight/standards/coding-conventions.md`.
*   **`ConsensusChallengeGater`**: When any auditor flags a 🔴 **Blocker**, an independent challenger agent is invoked with an adversarial prompt to verify if the issue can be disproved. Unverified blockers are demoted to 🟡 Major or discarded.

#### E. Living Micro-Patch Engine
*   When code changes legitimately depart from the approved `plan.md` due to unforeseen implementation realities, the engine generates an inline patch: `.insight/features/<feature-id>/plan.patch.md`.
*   Running `insight patch accept <feature-id>` (or PR comment `/insight accept-patch`) merges the patch into `plan.md` and updates `manifest.json` without invalidating existing approvals.

---

### 3. Data Schemas & State Management

#### A. Feature Plan Contract Schema (`.insight/features/<feature-id>/plan.md`)
```yaml
---
insight_schema: "1.0.0"
feature_id: "orders-settlement-stream"
standards_version: "2.1.0"
source: "jira:PROJ-102"
spec_hash: "a3f5c1d8829ef2e09b1103f6f9479b183642398402482319ef4726410427bfae"
status: "approved" # draft | in_review | approved | superseded
sign_off:
  approved_by: "salarvand"
  approved_at: "2026-11-20T12:00:00Z"
  commit_sha: "e7a31b4"
---

# Feature Implementation Plan: [PROJ-102] Orders Settlement Stream

## 1. Requirements Matrix
* **[REQ-01]**: Ingest Kafka trade events with idempotent message deduplication.
* **[REQ-02]**: Calculate atomic net settlement balance using Decimal precision.
* **[REQ-03]**: Persist transaction state transitions with optimistic locking.

## 2. In-Scope Modules & File Targets
* `src/settlement/consumer.ts` (Modify: integrate idempotency cache)
* `src/settlement/calculator.ts` (Create: decimal calculation logic)
* `src/db/migrations/20261120_settlement.sql` (Create: ledger schema)

## 3. Explicit Out-of-Scope (Scope Guard)
* External bank API transfers (deferred to PROJ-108).
* Settlement dispute reporting UI.

## 4. Architectural Invariants
* [ARCH-01]: No floating-point math for financial values (`use Decimal.js`).
* [ARCH-02]: Direct database writes outside `SettlementRepository` are prohibited.
```

#### B. Integrity Manifest (`.insight/features/<feature-id>/manifest.json`)
```json
{
  "feature_id": "orders-settlement-stream",
  "spec_hash": "a3f5c1d8829ef2e09b1103f6f9479b183642398402482319ef4726410427bfae",
  "plan_hash": "9c82b1fa481e...",
  "approved_by": "salarvand",
  "approved_at": "2026-11-20T12:00:00Z",
  "last_audit": {
    "commit_sha": "d820fa1",
    "timestamp": "2026-11-20T12:30:00Z",
    "verdict": "PASSED",
    "blockers_count": 0,
    "majors_count": 1,
    "nits_count": 3
  }
}
```

---

### 4. Lifecycle State Machine

```mermaid
stateDiagram-v2
    [*] --> UNPLANNED: New Feature Branch / Ticket Ingest
    UNPLANNED --> PLAN_DRAFT: insight plan (AST & Spec Ingestion)
    PLAN_DRAFT --> PRE_VALIDATING: Trigger Pre-Validation Swarm
    PRE_VALIDATING --> PLAN_REVISE: 🔴 Blocker Detected in Plan
    PLAN_REVISE --> PLAN_DRAFT: Edit / Re-grill
    PRE_VALIDATING --> PLAN_PENDING_APPROVAL: Pre-Validation Passed
    PLAN_PENDING_APPROVAL --> PLAN_APPROVED: insight approve / Sign-off Stamped
    
    PLAN_APPROVED --> AUDITING: Code Changes / PR Opened / insight audit
    AUDITING --> AUDIT_PASSED: Zero Blockers
    AUDITING --> AUDIT_BLOCKED: 🔴 Blocker Detected in Diff
    AUDITING --> PATCH_PROPOSED: Legitimate Drift Detected
    
    PATCH_PROPOSED --> PLAN_APPROVED: insight patch accept
    AUDIT_BLOCKED --> AUDITING: Code Fix Committed
    AUDIT_PASSED --> MERGED: PR Merged / Code Released
    MERGED --> [*]
```


--------------------------------------------------------------------------------

## Alternatives Considered

### Alternative A: Global Unpartitioned Plan Storage

*   **Pros**: Simpler initial implementation with a single configuration and tracking file (e.g., `.insight/plans.json` or a flat `.insight/plan.md`).
*   **Cons**: Multiple feature branches modifying the same file cause frequent Git merge conflicts. It prevents maintaining an immutable historical audit record for completed features.
*   **Reason for Rejection**: Rejected by author: Concurrent feature teams working on separate Git branches require isolated workspace domains. Partitioning into `.insight/features/<feature-id>/` provides branch isolation, clean merge semantics, and permanent traceability.

### Alternative B: Framework-Branded Tooling & Directory Namespaces

*   **Pros**: Reuses existing framework naming conventions out-of-the-box without establishing a new product brand.
*   **Cons**: Exposes external framework internals to end users and corporate clients, risks namespace collisions, and prevents establishing a clean, enterprise-grade product identity.
*   **Reason for Rejection**: Rejected by author: The governance tool must operate under an exclusive, vendor-neutral identity (`.insight/` and the `insight` CLI) with zero framework branding in user-facing configurations, paths, or schemas.

### Alternative C: Uncapped In-Git Diff Patch Retention

*   **Pros**: Keeps 100% of the raw audit history self-contained within the Git repository without requiring external storage dependencies.
*   **Cons**: Storing multi-megabyte diff patches and execution logs for hundreds of features quickly leads to repository bloat, slow clone operations, and wasted storage.
*   **Reason for Rejection**: Rejected by author: Large diff traces must be capped (e.g., 500KB threshold). Files exceeding the cap commit only SHA-256 content digests in `manifest.json`, offloading raw traces to external artifact caches or CI build artifacts.

### Alternative D: Direct Diff-to-Spec Review Without Intermediate Plan Synthesis

*   **Pros**: Skips Phase 1 planning, allowing immediate review of pull requests directly against Jira Acceptance Criteria.
*   **Cons**: Jira tickets are frequently unstructured, ambiguous, and detached from codebase symbols. LLMs reviewing diffs directly against raw AC exhibit high false-positive rates and fail to catch subtle architectural boundary violations.
*   **Reason for Rejection**: Rejected by author: Shifting governance left by generating a grounded, inspectable implementation plan that is approved before code diff auditing eliminates speculative review comments and guarantees technical alignment.

### Alternative E: Full-Repository Vector Indexing (RAG)

*   **Pros**: Provides broad semantic similarity search across arbitrary natural language documentation and code comments.
*   **Cons**: Non-deterministic retrieval, high ingestion latency, semantic drift, and hallucinated relationship boundaries when resolving symbol call-graphs.
*   **Reason for Rejection**: Rejected by author: Replaced by deterministic AST symbol graph slicing and pre-computed `.insight/bootstrap/` codebase maps, ensuring exact type/signature resolution with 90% lower token consumption.

--------------------------------------------------------------------------------

## Non-Functional Requirements

### 1. Security & Privacy
*   **Zero-Exfiltration Sandbox**: Evaluator subagents operate in isolated, read-only sandboxes with network egress disabled during diff audits.
*   **Pre-Flight Secret Scrubbing**: All diff chunks, Jira descriptions, and file slices pass an automated regex and AST secret sanitizer to strip API keys, tokens, and PII before dispatch to LLM models.
*   **Cryptographic Audit Integrity**: Feature approvals and audit verdicts are signed with SHA-256 HMAC digests in `manifest.json`.

### 2. Performance & Latency Budgets
*   **Local CLI Ingestion & Slicing**: Plan generation and symbol slicing complete in under 15 seconds on local developer hardware.
*   **CI Pipeline Gating**:
    *   Tier 1 (Deterministic AST & Schema checks): $< 10$ seconds.
    *   Tier 2 (Parallel Stateless Audits): $< 45$ seconds.
    *   Tier 3 (Consensus Challenge & Report Synthesis): $< 90$ seconds total CI run.
*   **Token Budget Optimization**: AST chunking caps diff context to 4,000 tokens per auditor, preventing context exhaustion and minimizing LLM inference costs.

### 3. Reliability & Fallbacks
*   **Offline Mode**: When Jira APIs are unreachable or offline, the CLI falls back seamlessly to local specification files (`--from ./docs/spec.md`) without blocking developers.
*   **Race Condition Mitigation**: Diff evaluations track git `head_sha`. Subsequent pushes to an open PR immediately cancel in-flight audit runs and invalidate stale review comments.


--------------------------------------------------------------------------------

## Detailed Implementation Plan

### Target Files to Create/Modify

#### 1. `package.json` (Create)
*   **Type / Scope**: Build & Dependency Manifest (Node.js/TypeScript).
*   **Proposed Changes**: Define project metadata for `@insight/core`. Declare core dependencies: `@antigravity/sdk` (orchestration runtime), `commander` (CLI scaffolding), `@octokit/rest` (GitHub API), `@gitbeaker/rest` (GitLab API), `axios` (Jira REST client), `zod` (runtime schema validation), `tree-sitter` & language parsers (AST symbol extraction), `chalk` & `ora` (terminal UI). Declare build and test scripts.

#### 2. `tsconfig.json` (Create)
*   **Type / Scope**: TypeScript Compiler Configuration.
*   **Proposed Changes**: Configure TypeScript targeting ES2022 with `NodeNext` module resolution, strict type checking (`strict: true`), source maps, and declaration outputs mapped to `dist/`.

#### 3. `src/cli/index.ts` (Create)
*   **Type / Scope**: CLI Entry Point Binary (`insight`).
*   **Proposed Changes**: Register commands using Commander: `insight plan`, `insight approve`, `insight audit`, `insight patch`, and `insight check`. Configure global options (`--verbose`, `--config`, `--dry-run`), version banner, and unified error boundary handling.

#### 4. `src/cli/commands/plan.ts` (Create)
*   **Type / Scope**: Command Handler (`insight plan`).
*   **Proposed Changes**: Implement CLI workflow for feature planning. Accept `--jira <key>` or `--from <path>`. Initialize `RequirementsIngestionEngine`, load `.insight/bootstrap/` maps via `BootstrapReader`, extract symbol slices via `SymbolGraphSlicer`, invoke `ElephantSynthesizer` to draft `plan.md`, trigger `PreValidationSwarm`, and output summary status with approval instructions.

#### 5. `src/cli/commands/approve.ts` (Create)
*   **Type / Scope**: Command Handler (`insight approve`).
*   **Proposed Changes**: Accept `<feature-id>`. Read `.insight/features/<feature-id>/plan.md`. Verify all pre-validation blockers are resolved. Compute SHA-256 digests (`spec_hash`, `plan_hash`). Seal frontmatter with `status: approved`, timestamp, and current `commit_sha`. Write or update `.insight/features/<feature-id>/manifest.json`.

#### 6. `src/cli/commands/audit.ts` (Create)
*   **Type / Scope**: Command Handler (`insight audit`).
*   **Proposed Changes**: Accept `<feature-id>` and optional `--base <ref>` (defaulting to `main` or repository default). Extract working tree git diff via `LocalGitAdapter`. Load sealed `plan.md`. Chunk diff via `DiffChunker`. Dispatch stateless multi-lens audit swarm. Run `ConsensusChallengeGater` on detected blockers. Print color-coded terminal triage report. Return non-zero exit code if blockers remain.

#### 7. `src/cli/commands/patch.ts` (Create)
*   **Type / Scope**: Command Handler (`insight patch`).
*   **Proposed Changes**: Subcommands `accept` and `reject`. `accept` reads `.insight/features/<feature-id>/plan.patch.md`, applies the patch diff directly to `plan.md`, recomputes `plan_hash` in `manifest.json`, and deletes the patch file. `reject` discards the patch file.

#### 8. `src/cli/commands/check.ts` (Create)
*   **Type / Scope**: CI Runner Command Handler (`insight check`).
*   **Proposed Changes**: Execution mode for GitHub Actions, GitLab CI, and Bitbucket Pipelines. Detects VCS environment variables (`GITHUB_EVENT_PATH`, `CI_MERGE_REQUEST_IID`, `BITBUCKET_PR_ID`). Instantiates appropriate remote VCS adapter. Verifies presence of approved `plan.md`. Runs diff audit on PR commit range. Posts or updates sticky PR comment and sets commit status check.

#### 9. `src/config/schema.ts` (Create)
*   **Type / Scope**: Core Schema Validation Module (Zod).
*   **Proposed Changes**: Define Zod schemas and TypeScript types for `.insight/config.json`, `.insight/features/<id>/manifest.json`, `.insight/standards/validation-rules.json`, and frontmatter of `plan.md`. Provide schema assertion utilities with descriptive validation error messages.

#### 10. `src/ingestion/types.ts` (Create)
*   **Type / Scope**: Requirements Ingestion Interfaces.
*   **Proposed Changes**: Export `NormalizedRequirement`, `AcceptanceCriteriaItem`, and `IRequirementsProvider` interface defining `fetchRequirements(sourceKey: string): Promise<NormalizedRequirement[]>`.

#### 11. `src/ingestion/jira_provider.ts` (Create)
*   **Type / Scope**: Jira Integration Provider.
*   **Proposed Changes**: Implement `IRequirementsProvider` using Axios to query Jira REST API v3 (`/rest/api/3/issue/{key}`). Parse Atlassian Document Format (ADF) description into plain markdown. Extract custom AC fields and child subtasks. Normalize into structured requirement tokens (`[REQ-01]`, `[REQ-02]`).

#### 12. `src/ingestion/markdown_provider.ts` (Create)
*   **Type / Scope**: Offline Markdown Specification Provider.
*   **Proposed Changes**: Implement `IRequirementsProvider` parsing local markdown specification files and architecture decision records (ADRs). Extract Gherkin feature blocks (`Given / When / Then`) and markdown bulleted criteria into normalized requirement items.

#### 13. `src/comprehension/bootstrap_reader.ts` (Create)
*   **Type / Scope**: Codebase Bootstrap Map Reader.
*   **Proposed Changes**: Ingest `.insight/bootstrap/repository-map.json` and `component-boundaries.md`. Provide fast lookup methods: `findModuleForFile(filePath: string)`, `getComponentBoundaries(modulePath: string)`, and `getExportedSignatures(modulePath: string)`.

#### 14. `src/comprehension/symbol_slicer.ts` (Create)
*   **Type / Scope**: AST Symbol Graph Extractor.
*   **Proposed Changes**: Uses Tree-sitter AST queries across target source files. Identifies public class declarations, interface definitions, function signatures, and import dependencies. Generates a bounded 2-hop symbol context slice formatted as concise typescript/python stubs ($\le 1,500$ tokens).

#### 15. `src/orchestration/elephant_synthesizer.ts` (Create)
*   **Type / Scope**: Elephant Plan Synthesis Coordinator.
*   **Proposed Changes**: Wraps Antigravity SDK session management to execute stateful plan drafting. Combines normalized requirements and symbol graph slices into `.insight/features/<feature-id>/plan.md`. Embeds confidence scoring logic to determine whether interactive grilling is required.

#### 16. `src/orchestration/pre_validation_swarm.ts` (Create)
*   **Type / Scope**: Multi-Lens Pre-Validation Dispatcher.
*   **Proposed Changes**: Spawns 3 ephemeral subagent evaluators concurrently via Antigravity SDK: (1) `ImplementationReadinessLens`, (2) `CodebaseDetailsLens`, and (3) `StructuralDesignLens`. Aggregates findings and returns a structured pass/fail verdict with actionable plan remediation items.

#### 17. `src/vcs/types.ts` (Create)
*   **Type / Scope**: VCS Abstraction Interfaces.
*   **Proposed Changes**: Define `IVCSAdapter`, `RawDiff`, `DiffFileHunk`, `CodeAnnotation`, `StickyCommentPayload`, and `CommitStatusPayload`.

#### 18. `src/vcs/local_git_adapter.ts` (Create)
*   **Type / Scope**: Local Git Version Control Adapter.
*   **Proposed Changes**: Implement `IVCSAdapter` using native child-process git executions (`git diff`, `git merge-base`, `git rev-parse`). Extract uncommitted or branch-specific diffs against a base branch.

#### 19. `src/vcs/github_adapter.ts` (Create)
*   **Type / Scope**: GitHub Platform Adapter.
*   **Proposed Changes**: Implement `IVCSAdapter` using `@octokit/rest`. Post and update sticky PR overview comments, submit line-level review annotations on diff chunks, and register GitHub Check Run statuses (`in_progress`, `completed`, `conclusion: failure | success`).

#### 20. `src/vcs/gitlab_adapter.ts` (Create)
*   **Type / Scope**: GitLab Platform Adapter.
*   **Proposed Changes**: Implement `IVCSAdapter` using `@gitbeaker/rest`. Manage Merge Request discussion threads, post summary notes, and submit commit pipeline status reports via GitLab Commit Status API.

#### 21. `src/vcs/bitbucket_adapter.ts` (Create)
*   **Type / Scope**: Bitbucket Cloud Platform Adapter.
*   **Proposed Changes**: Implement `IVCSAdapter` targeting Bitbucket Cloud REST API 2.0. Handle pull request comments, file-level comments, and build commit status updates.

#### 22. `src/audit/diff_chunker.ts` (Create)
*   **Type / Scope**: Semantic Diff Chunker & Filter.
*   **Proposed Changes**: Parse raw unified diff strings into per-file and per-function hunks. Match file paths against `.insightignore` and global exclusion patterns (lockfiles, minified bundles, generated binaries). Chunk remaining diff hunks into semantic packages bounded by a 4,000-token limit.

#### 23. `src/audit/goldfish_swarm.ts` (Create)
*   **Type / Scope**: Stateless Parallel Audit Dispatcher.
*   **Proposed Changes**: Launches isolated, stateless subagent evaluators across 4 distinct lenses: (1) `SpecComplianceAuditor`, (2) `ArchitectureAuditor`, (3) `SecurityAuditor`, and (4) `CleanCodeAuditor`. Transmits strictly bounded inputs `(DiffChunk, PlanSlice, StandardsSlice)`. Enforces token timeouts and collects raw JSON finding tuples.

#### 24. `src/audit/consensus_gater.ts` (Create)
*   **Type / Scope**: Adversarial Blocker Challenge Validator.
*   **Proposed Changes**: Filters all reported 🔴 Blocker findings. For each blocker, invokes an independent challenger agent with an adversarial prompt tasked with disproving the finding against the diff chunk. Disproved blockers are automatically demoted to 🟡 Major or purged.

#### 25. `src/audit/synthesizer.ts` (Create)
*   **Type / Scope**: Audit Result Synthesizer & Patch Generator.
*   **Proposed Changes**: Normalizes and deduplicates findings from the audit swarm. Generates the final Markdown triage report (Blockers, Majors, Nits). If legitimate spec divergence is detected, generates `.insight/features/<feature-id>/plan.patch.md` for one-click developer acceptance.

#### 26. `tests/unit/ingestion.test.ts` (Create)
*   **Type / Scope**: Unit Test Driver.
*   **Proposed Changes**: Test suite using Vitest/Jest validating Jira ADF parsing, Gherkin markdown extraction, requirement token generation, and error handling for malformed input.

#### 27. `tests/unit/symbol_slicer.test.ts` (Create)
*   **Type / Scope**: Unit Test Driver.
*   **Proposed Changes**: Validate Tree-sitter symbol graph slicing across sample TypeScript and Python source files, verifying 2-hop boundary containment and token bounds.

#### 28. `tests/unit/pre_validation.test.ts` (Create)
*   **Type / Scope**: Unit Test Driver.
*   **Proposed Changes**: Test pre-validation swarm logic, verifying that missing prerequisites and invalid symbol paths trigger plan rejection blockers.

#### 29. `tests/integration/cli_workflow.test.ts` (Create)
*   **Type / Scope**: E2E CLI Integration Test.
*   **Proposed Changes**: Execute full end-to-end local cycle in a temporary git sandbox: initialize repository, run `insight plan`, verify generated `plan.md`, execute `insight approve`, apply valid and invalid code diffs, run `insight audit`, and assert expected terminal exit codes.

#### 30. `tests/integration/ci_runner.test.ts` (Create)
*   **Type / Scope**: CI Webhook Integration Test.
*   **Proposed Changes**: Simulate GitHub Action PR event payload with mock Octokit HTTP server. Verify PR check enters pending status, sticky comment is posted, and approving comment resolves check to success.

---

### Verification Plan

*   **Compilation & Build**:
    ```bash
    npm run build
    ```
    *Strict TypeScript compilation (`tsc --noEmit`) with zero type errors.*

*   **Unit Tests**:
    ```bash
    npm run test:unit
    ```
    *Execute Vitest suite covering `src/ingestion/`, `src/comprehension/`, `src/config/`, and `src/audit/` with a minimum of 85% branch coverage.*

*   **Static Analysis & Linting**:
    ```bash
    npm run lint && npm run format:check
    ```
    *ESLint and Prettier validation with zero warnings.*

*   **E2E Integration Test**:
    ```bash
    npm run test:integration
    ```
    *Full sandbox simulation testing local CLI workflows (`plan` $\rightarrow$ `approve` $\rightarrow$ `audit`) and remote CI mock webhooks.*

--------------------------------------------------------------------------------

<!-- Provenance: Indicates initial structural drafting via EGM. -->

*Drafted with EGM*
