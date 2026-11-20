---
name: insight-plan
description: >-
  Synthesize a grounded implementation plan from specifications, Jira tickets, or doc folders.
  Executes codebase comprehension, confidence-gated alignment probing, draft plan generation,
  multi-lens pre-validation, and cryptographic manifest sign-off under .insight/features/<id>/.
---

# Insight Plan Synthesis Runbook

Use this skill when the user runs `/insight-plan` or requests an implementation plan, feature architecture contract, or spec-to-plan synthesis.

## Pipeline Steps

### 1. Feature ID Resolution
- Extract explicit `--feature-id <id>` from the prompt, or infer from current git branch (e.g. `feature/trade-exec` -> `trade-exec`), or prompt the user.
- Enforce lowercase kebab-case validation: `^[a-z0-9]+(-[a-z0-9]+)*$`.
- Initialize directory `.insight/features/<feature-id>/` if not already present.

### 2. Specification Ingestion
- Read the source requirements provided by the user (Markdown specification file, doc directory, or Jira ticket text).
- Normalize requirements into atomic tokens: `[REQ-01]`, `[REQ-02]`, etc.
- Write normalized requirements to `.insight/features/<feature-id>/spec.md`.
- Compute SHA-256 hash of `spec.md` as `spec_hash`.

### 3. Codebase Comprehension & Bootstrap Inspection
- Check if `.insight/bootstrap/repository-map.json` and `.insight/bootstrap/component-boundaries.md` exist. If present, read them to understand module boundaries and exported symbols.
- Perform targeted file reads or AST queries on candidate source directories to identify existing patterns, shared utilities, and dependency injection interfaces.
- Avoid full-repository re-parsing; slice bounded contexts around files to be modified.

### 4. Confidence-Gated Alignment Probing
- Assess alignment confidence ($0 \le S \le 100$) between external requirements and existing architecture.
- If ambiguous requirements, conflicting contracts, or high blast-radius changes are detected ($S < 90$), use the `ask_question` tool to clarify architectural decisions one by one before committing the draft.

### 5. Plan Draft Generation
- Draft `.insight/features/<feature-id>/plan.md` using the template at [plan-template.md](./resources/plan-template.md).
- Ensure explicit sections:
  1. **Requirements Matrix**: Mapped `[REQ-xx]` items.
  2. **In-Scope Modules & File Targets**: Concrete paths demarcated with `(Create)` or `(Modify)`.
  3. **Explicit Out-of-Scope (Scope Guard)**: Prevent scope creep.
  4. **Architectural Invariants**: Mandatory `[ARCH-xx]` rules.
  5. **Verification & Test Plan**: Unit test commands and test scenarios.
- Set frontmatter `status: "draft"`.

### 6. Multi-Lens Pre-Validation
- Run pre-validation evaluating `plan.md` across 3 evaluation lenses:
  - **Implementation Readiness**: Verify concrete file targets, prerequisite migrations, test commands.
  - **Codebase Details**: Check symbol existence, function signatures, module boundaries.
  - **Structural Design**: Audit layer encapsulation and design patterns.
- Record findings into `.insight/features/<feature-id>/pre-validation.json`.

### 7. Sign-Off Gate & Manifest Sealing
- If 🔴 Blockers exist in `pre-validation.json`, revise `plan.md` and re-validate.
- Once clean or approved by the user:
  - Compute SHA-256 of `plan.md` normalized markdown body (excluding YAML frontmatter) as `plan_hash`.
  - Update `plan.md` frontmatter status to `approved`.
  - Write `.insight/features/<feature-id>/manifest.json` with `spec_hash`, `plan_hash`, `status: "approved"`, `approved_by`, and timestamp.
- Present a concise completion summary indicating the plan is sealed and ready for feature implementation.
