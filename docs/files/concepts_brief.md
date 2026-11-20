# Insight: Autonomous Code Governance & Specification Lifecycle Platform

* **Author:** salarvand
* **Date:** 2026-11-20

## Overview

Insight is an environment-agnostic code governance and review platform operating under an exclusive, proprietary product identity with zero framework-specific branding in project structures, CLI binaries, or configuration schemas. The platform functions across local developer workstations (via the `insight` CLI) and remote version control systems (GitHub Actions, GitLab CI, Bitbucket Pipelines).

Insight partitions all governance assets into an inspectable, version-controlled repository layout (`.insight/`). Bootstrapped codebase maps reside in `.insight/bootstrap/`, central architecture baselines and standards reside in `.insight/architecture/` and `.insight/standards/`, and each specification or feature is isolated in its own dedicated capsule directory (`.insight/features/<feature-id>/`). Before implementation or pull request reviews begin, Insight inspects the existing codebase and bootstrap maps to reconcile external requirements (from Jira REST API, project markdown specifications, or project doc directories) into a grounded implementation plan. The plan undergoes automated pre-validation across multiple review lenses and requires explicit user sign-off. Subsequent code diffs are evaluated directly against this approved contract to identify omissions, scope creep, and architectural violations.

## Analysis

### Repository Architecture & File Taxonomy (`.insight/`)
Insight organizes all governance artifacts at the project root to guarantee project-wide traceability:
```
.insight/
├── bootstrap/                        # Repository Codebase Map & Subtree Architecture
│   ├── repository-map.json           # Comprehensive module graph & directory index
│   ├── component-boundaries.md       # Domain boundaries & sub-system partitions
│   └── modules/                      # Structured per-package / per-directory architecture summaries
├── architecture/                     # Central System Architecture Baselines
│   ├── baselines.md                  # Core structural contracts & tech stack limits
│   ├── adrs/                         # Architecture Decision Records
│   └── boundaries.json               # Module encapsulation & dependency rules
├── standards/                        # Central Repository Standards
│   ├── coding-conventions.md         # Formatting, naming, idioms
│   ├── validation-rules.json         # Automated linting & schema rules
│   └── review-rubrics.md             # Governance evaluation standards
├── features/                         # Dedicated Per-Feature Partitioning
│   └── <feature-id>/                 # e.g., orders-settlement-stream
│       ├── spec.md                   # Ingested requirements & acceptance criteria
│       ├── plan.md                   # Grounded implementation plan contract
│       ├── pre-validation.json       # Pre-flight compliance & verification verdicts
│       ├── manifest.json             # Sign-off signatures & SHA-256 integrity hashes
│       └── diff-audit.patch          # Normalized patch diff capture for post-audit
└── config.json                       # Central Insight platform configuration
```

### Two-Phase Execution Lifecycle
1. **Phase 1: Codebase Comprehension, Plan Synthesis & Sign-Off Gate**
   - **Repository Bootstrap Inspection**: Reads `.insight/bootstrap/` to understand pre-indexed module relationships, boundaries, and existing utilities without full-repo AST re-parsing.
   - **AST & Symbol Graph Slicing**: Bounded 2-hop symbol extraction maps existing patterns, interfaces, and dependencies directly into the feature context.
   - **Interactive Alignment**: Reconciles Jira AC or local specs with existing code. Confidence-gated grilling resolves design ambiguity without redundant developer friction.
   - **Multi-Lens Pre-Validation**: Evaluates `plan.md` across implementation readiness, codebase symbol accuracy, and structural design before sign-off.
   - **Sign-Off Enforcement**: The developer executes `insight approve <feature-id>`, which seals `plan.md` and generates cryptographic integrity hashes in `manifest.json`.
2. **Phase 2: Code Diff Audit & Divergence Reporting**
   - On PR submission or local `insight audit <feature-id>`, the engine compares code changes against the approved `plan.md`.
   - Audits diff chunks against plan tokens (`[REQ-xx]`, `[ARCH-xx]`) and central standards (`.insight/standards/`).
   - Reports discrepancies (missing requirements, scope creep, boundary breaks) categorized as 🔴 Blocker, 🟡 Major, or 🟢 Nit.

### Inventive Contradictions & Pattern Resolutions (TRIZ)
1. **Audit Immutability vs. Repository Git Bloat**:
   - *Separation in Space & Content Addressing*: Commit compact deterministic manifests (`manifest.json` with SHA-256 digests and patches capped at 500KB). Offload oversized diff traces to external artifact caches referenced by content hash.
2. **Feature Capsule Autonomy vs. Central Standard Drift**:
   - *Version-Locked Standards & Dual-Mode Audit*: Each feature embeds a pinned baseline pointer (`standards_version: "1.2.0"`). Audits support both *Historical Compliance* (against pinned standards) and *Current Parity* (against HEAD standards with drift detection).
3. **Rigid Pre-Approved Plans vs. Emerging Code Realities**:
   - *Living Micro-Patches*: When code reveals legitimate implementation trade-offs, Insight generates an inline patch (`plan.patch.md`). One-command acceptance (`insight patch accept <feature-id>`) updates the plan without restarting reviews.
4. **Noise-Free Feedback vs. False-Positive Hallucinations**:
   - *Consensus Challenge Gating*: Any 🔴 Blocker is routed to an adversarial validator subagent to attempt disproving the issue before posting.

### Secondary Trade-offs & Operational Safeguards
- **Zero Framework Leakage**: Schemas use pure vendor-neutral URIs (`schema.insight.dev/v1/`). CLI binaries, directory roots, and environment variables adhere strictly to `INSIGHT_*`.
- **Cache Isolation**: Ephemeral runtimes, symbol indices, and scratch buffers reside in `.insight/.cache/` (automatically gitignored).
- **Identifier Hygiene**: Feature IDs enforce lowercase-hyphenated kebab-case (`^[a-z0-9]+(-[a-z0-9]+)*$`) to eliminate cross-platform Windows/Linux collisions.

### Ideal Final Result (IFR)
Every code change in any local branch or pull request is verified against a pre-approved, codebase-grounded specification capsule in `.insight/features/`, guaranteeing zero architectural drift, zero false-positive review noise, and an immutable audit trail.

## Goals vs. Non-Goals

* **In-Scope Goals:**
  - Dedicated CLI binary (`insight`) and headless CI integration (GitHub Actions, GitLab CI, Bitbucket Pipelines).
  - Clean, unbranded repository directory layout under `.insight/` with dedicated `.insight/bootstrap/` codebase maps, central architecture baselines, and isolated per-feature directories.
  - Requirement ingestion from Jira REST API, local markdown specification files, or workspace doc directories into `.insight/features/<feature-id>/spec.md`.
  - Hierarchical AST symbol graph extraction combined with pre-computed `.insight/bootstrap/` maps for deep codebase comprehension.
  - Pre-validation and user sign-off workflow sealing `.insight/features/<feature-id>/plan.md`.
  - Automated diff-to-plan divergence auditing with consensus verification on blockers.
  - Patch size caps, SHA-256 manifest signatures, and living micro-patches.

* **Out-of-Scope Non-Goals:**
  - Replacing language formatters or AST syntax linters (Prettier, Black, ESLint).
  - Autonomous merge operations without human intervention.
  - Full compiler-level AST reproduction replacing Language Server Protocols (LSP).

## Alternatives Weighed

- **Global Unpartitioned Plan Storage**: Rejected because storing all plans in a single file or directory causes git merge conflicts across parallel feature branches and prevents historical re-auditing.
- **Framework-Branded Tooling & Paths**: Rejected by author to ensure the platform maintains a clean, proprietary product identity without external framework entanglements.
- **Uncapped Diff Commits in Git**: Rejected due to repository bloat; large diff traces are offloaded with cryptographic hash referencing.

## Key Decisions & Staging for Next Steps

1. **Product Namespace**: Adopt `Insight` as the formal product identity, `.insight/` as the project root folder, and `insight` as the CLI executable.
2. **Bootstrap Directory**: House bootstrapped codebase maps, directory indexes, and component boundary maps under `.insight/bootstrap/`.
3. **Feature Capsule Structure**: Enforce standard files inside each `.insight/features/<feature-id>/` partition: `spec.md`, `plan.md`, `pre-validation.json`, `manifest.json`, and `diff-audit.patch`.
4. **Transition to egm-draft**: Forward this finalized brief to `/egm-draft` to specify CLI command interfaces, JSON schema definitions, and workflow execution state machines.
