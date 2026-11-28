---
name: insight-plan
license: Apache-2.0
description: >-
  Synthesize a grounded implementation plan from specifications, Jira tickets, or doc folders.
  Executes interactive scope grilling, automatic architecture bootstrapping, multi-lens
  pre-validation, and compiles strictly ONE comprehensive plan.md (without YAML frontmatter)
  concluding with a 1-click Executable Agent Prompt Block under .insight/features/<id>/.
---

# Insight Plan Synthesis Runbook

Use this skill when the user runs `/insight-plan` or requests an implementation plan, feature architecture contract, or spec-to-plan synthesis.

## Pipeline Steps

### 1. Interactive Grill-Me Clarification Gate
- If `--feature-id` is missing:
  - Inspect git branch (e.g. `feature/order-book` -> `order-book`) and existing features under `.insight/features/`.
  - Prompt user using the `ask_question` tool:
    - `question`: "Which feature ID should this implementation plan be created for?"
    - `options`:
      - `"(Recommended) <Inferred from branch or latest feature>"`
      - `"<Other feature or custom ID>"`
  - Enforce lowercase kebab-case validation: `^[a-z0-9]+(-[a-z0-9]+)*$`.
- If specification source or requirements text is missing:
  - Prompt user using `ask_question`:
    - `question`: "What source specification or requirements should ground this plan?"
    - `options`:
      - `"(Recommended) Scan workspace docs/ directory for specifications"`
      - `"Input Jira ticket / feature description directly"`
      - `"Specify custom specification file path"`
- Initialize directory `.insight/features/<feature-id>/` if not already present.

### 2. Bootstrap Prerequisite Check & Auto-Provisioning
- Check whether `.insight/bootstrap/repository-map.json` and `.insight/bootstrap/README.md` exist.
- **If bootstrap files are missing**:
  - Automatically initiate architecture bootstrapping first.
  - Run the Bootstrap Scope Grill-Me Gate: ask user via `ask_question` which solution parts/directories to bootstrap, defaulting to the entire codebase (`.`).
  - Generate mirrored dossiers under `.insight/bootstrap/` and synthesize `repository-map.json`.
- Read `.insight/bootstrap/repository-map.json` and component dossiers to ground subsequent planning.

### 3. Specification Ingestion & Codebase Grounding
- Ingest and normalize user requirements into atomic tokens: `[REQ-01]`, `[REQ-02]`, etc.
- Cross-reference candidate components with `.insight/bootstrap/repository-map.json` to identify reusable services, utilities, and dependency injection patterns.
- Avoid full-repository re-parsing; slice bounded contexts around files to be created or modified.

### 4. Confidence-Gated Alignment Probing
- Assess alignment confidence ($0 \le S \le 100$) between external requirements and existing architecture.
- If ambiguous requirements, conflicting contracts, or high blast-radius changes are detected ($S < 90$), use the `ask_question` tool to walk down architectural decisions sequentially before drafting.
- For high-ambiguity or cross-cutting architectural trade-offs, optionally structure an in-memory ideation pass using [concepts-brief-template.md](./resources/concepts-brief-template.md) before drafting `plan.md`.

### 5. Multi-Lens Pre-Validation Audit
- Evaluate the draft plan in-memory (producing zero intermediate `.md` files) across all 6 pre-validation reviewer lenses:
  1. **Zoom-Out & Simplicity (`insight-zoom-out-reviewer`)**: Audit YAGNI, root-problem alignment, ecosystem reuse, and TRIZ contradictions against [zoom-out-standard.md](../insight-review/resources/review-standards/zoom-out-standard.md).
  2. **Comprehension (`insight-comprehension-reviewer`)**: Audit self-containment, undefined terms, and vague claims against [comprehension-standard.md](../insight-review/resources/review-standards/comprehension-standard.md).
  3. **Design Critique (`insight-design-critic`)**: Audit SOLID boundaries, state machine completeness, security/secrets, and resource budgets against [feature-spec-standard.md](../insight-review/resources/review-standards/feature-spec-standard.md).
  4. **Implementation Readiness (`insight-readiness-reviewer`)**: Audit concrete file targets, topological phasing, symbol compatibility, and deterministic test commands against [implementation-readiness-standard.md](../insight-review/resources/review-standards/implementation-readiness-standard.md).
  5. **Structural Layout (`insight-structural-reviewer`)**: Audit heading hierarchy, schema/code-block validity, Mermaid syntax, and [plan-template.md](./resources/plan-template.md) compliance.
  6. **Technical Style (`insight-style-reviewer`)**: Audit precision, terminology consistency, fluff removal, and acronym discipline.
- Synthesize pre-validation findings (`🔴 Blocker`, `🟡 Major`, `🟢 Nit`) directly into `## 7. Multi-Lens Pre-Validation Verdicts` of `plan.md`. Resolve any `🔴 Blocker` before marking status `Approved`.

### 6. Single Comprehensive `plan.md` Sealing
- Compile everything via `insight-plan-synthesizer` into strictly **ONE** file: `.insight/features/<feature-id>/plan.md`.
- **Zero Sidecar Files**: Do NOT emit separate `manifest.json`, `pre-validation.json`, or `spec.md`.
- **Zero YAML Frontmatter**: Store all metadata and approval tracking exclusively in Markdown sections using [plan-template.md](./resources/plan-template.md).
- Ensure the header metadata block (`Feature ID`, `Status`: `Draft` | `Pending Approval` | `Approved` | `Superseded`, `Author / Approver`, `Git Commit Base`, `Last Updated`, `Specification Source`) and all 10 numbered sections match [plan-template.md](./resources/plan-template.md):
  1. **Executive Summary & Raw Requirements**: Normalized requirements and background context.
  2. **Requirements Matrix**: Mapped `[REQ-xx]` atomic requirements.
  3. **Architecture Grounding & Bootstrap Insights**: Boundaries and reusable services from `.insight/bootstrap/`.
  4. **In-Scope Modules & File Targets**: Concrete paths demarcated with `(Create)` or `(Modify)`.
  5. **Explicit Out-of-Scope (Scope Guard)**: Prevent scope creep.
  6. **Architectural Invariants**: Mandatory `[ARCH-xx]` rules grounded in bootstrap dossiers.
  7. **Multi-Lens Pre-Validation Verdicts**: Embedded 6-lens audit table and blocker status.
  8. **Verification & Test Plan**: Unit test commands and integration test scenarios.
  9. **Approval & Sign-Off Record**: Sign-off metadata (`Approved By`, `Approval Date`, `Git Commit Base`, `Sign-Off Status`).
  10. **Executable Agent Prompt Block**: A self-contained fenced code block (` ```markdown ... ``` `) containing complete persona, context, targets, requirements checklist, and step-by-step implementation instructions for an autonomous coding agent to begin execution immediately.
- Present a concise completion summary with a clickable link to `plan.md` indicating the plan is sealed and ready for feature implementation.
