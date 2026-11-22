---
name: insight-plan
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

### 5. Multi-Lens Pre-Validation Audit
- Evaluate the plan in-memory across 3 evaluation lenses:
  - **Implementation Readiness**: Verify concrete file targets, prerequisite migrations, test commands.
  - **Codebase Details**: Check symbol existence, function signatures, module boundaries against bootstrap dossiers.
  - **Structural Design**: Audit layer encapsulation, dependency direction, and architectural invariants.
- Synthesize pre-validation findings (Blockers, Majors, Nits) for direct inclusion into `plan.md`.

### 6. Single Comprehensive `plan.md` Sealing
- Compile everything into strictly **ONE** file: `.insight/features/<feature-id>/plan.md`.
- **Zero Sidecar Files**: Do NOT emit separate `manifest.json`, `pre-validation.json`, or `spec.md`.
- **Zero YAML Frontmatter**: Store all metadata and approval tracking exclusively in Markdown sections using [plan-template.md](./resources/plan-template.md).
- Ensure explicit sections:
  1. **Feature Metadata & Status**: Feature ID, Status (`Draft` / `Approved`), Author, Timestamp.
  2. **Executive Summary & Ingested Spec**: Normalized requirements and background context.
  3. **Requirements Matrix**: Mapped `[REQ-xx]` items.
  4. **Codebase Grounding & Architecture Invariants**: Mandatory `[ARCH-xx]` rules grounded in bootstrap dossiers.
  5. **In-Scope Modules & File Targets**: Concrete paths demarcated with `(Create)` or `(Modify)`.
  6. **Explicit Out-of-Scope (Scope Guard)**: Prevent scope creep.
  7. **Multi-Lens Pre-Validation Verdicts**: Embedded audit table and blocker status.
  8. **Verification & Test Plan**: Unit test commands and integration test scenarios.
  9. **Approval & Sign-Off Record**: Sign-off table with approver, date, and status.
  10. **Executable Agent Prompt Block**: A self-contained fenced code block (` ```markdown ... ``` `) containing complete persona, context, targets, requirements checklist, and step-by-step implementation instructions for an autonomous coding agent to begin execution immediately.
- Present a concise completion summary indicating the plan is sealed and ready for feature implementation.
