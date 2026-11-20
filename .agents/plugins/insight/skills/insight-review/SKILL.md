---
name: insight-review
description: >-
  Execute the full 5-phase EGM design review pipeline on a design document or plan.
  Spawns independent reviewer subagents across Initial Zoom Out, Comprehension,
  Design Critique, Intermediate Zoom Out, and Implementation Readiness, then generates
  a consolidated remediation report with complete traceability.
---

# Insight EGM 5-Phase Review Runbook

Use this skill when the user runs `/insight-review` or asks to review a specification, design draft, plan, or architecture document.

## 1. Target Document Identification
- If target path passed explicitly in user prompt, use it.
- Otherwise, inspect `.insight/features/` or the current workspace for candidate design documents:
  - Check `.insight/features/<id>/plan.md`
  - Check `docs/designs/*.md`
  - Check root `design_draft.md` or similar files
- If multiple candidates exist and none is specified, prompt the user with `ask_question`.
- Resolve destination directory: `.insight/features/<feature-id>/reviews/` (create if needed, falling back to workspace root if no feature capsule exists).

## 2. Review Pipeline Execution

Execute the 5 review stages sequentially, running subagent lenses in parallel within stages:

### Stage 1: Initial Zoom Out
- **Agents**: Delegate to `insight-zoom-out-reviewer` (with inventive catalyst principles).
- **Scope**: Full target document.
- **Rubric**: [zoom-out-standard.md](./resources/review-standards/zoom-out-standard.md).
- **Output**: `<reviews-dir>/zoom_out_report.md`.

### Stage 2: Comprehension Test
- **Agents**: Delegate to `insight-comprehension-reviewer`.
- **Scope**: Full target document, splitting feature range and detailed implementation range.
- **Rubric**: [comprehension-standard.md](./resources/review-standards/comprehension-standard.md).
- **Output**: `<reviews-dir>/comprehension_report.md`.

### Stage 3: Design Critique
- **Agents**: Run 3 lenses in parallel:
  - `insight-design-critic` (system architecture, boundary isolation, security, non-functional requirements)
  - `insight-structural-reviewer` (formatting, heading hierarchy, template symmetry, state machine edges)
  - `insight-style-reviewer` (technical copy editing, clarity, brevity)
- **Scope**: Feature specification range (Sections 1 through 4 / non-implementation details).
- **Rubric**: [feature-spec-standard.md](./resources/review-standards/feature-spec-standard.md).
- **Output**: `<reviews-dir>/critic_report.md`.

### Stage 4: Intermediate Zoom Out
- **Agents**: Delegate to `insight-zoom-out-reviewer`.
- **Input**: Full document plus findings from Stages 1–3.
- **Focus**: YAGNI recalibration, evaluating whether proposed stage 1-3 remediations introduce excessive bloat or over-engineering.
- **Output**: `<reviews-dir>/intermediate_zoom_out_report.md`.

### Stage 5: Implementation Readiness
- **Agents**: Run in parallel:
  - `insight-readiness-reviewer` (pragmatic tech lead: exhaustive file list, build/test commands, phased milestones)
  - `insight-structural-reviewer` (schema definitions, verification command consistency)
  - `insight-style-reviewer` (brevity, clear instructions)
- **Scope**: Detailed implementation plan range.
- **Rubric**: [implementation-readiness-standard.md](./resources/review-standards/implementation-readiness-standard.md).
- **Output**: `<reviews-dir>/implementation_readiness_report.md`.

### Stage 6: Consolidated Synthesis
- **Agents**: Delegate to `insight-report-synthesizer`.
- **Input**: All 5 phase reports generated in stages 1–5.
- **Action**:
  - Deduplicate and normalize findings into:
    - 🔴 **Blocker Remediation Tasks**
    - 🟡 **Major Remediation Tasks**
    - 🟢 **Nit Cleanup Tasks**
  - Build cross-stage Traceability Matrix linking tasks to stage findings.
- **Output**: `<reviews-dir>/consolidated_review_report.md`.

## 3. Reporting & Completion
- Present a concise completion summary listing the blocker and major counts, linking directly to the generated `consolidated_review_report.md`.
- Provide the user with immediate, prioritized next steps.
