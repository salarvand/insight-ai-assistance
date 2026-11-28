# Feature Implementation Plan: <Feature Title>

* **Feature ID**: `<feature-id>`
* **Status**: `Draft` | `Pending Approval` | `Approved` | `Superseded`
* **Author / Approver**: `<author-handle>`
* **Git Commit Base**: `<base-commit-sha>`
* **Last Updated**: `<iso-8601-timestamp>`
* **Specification Source**: `<doc-path-or-jira-key>`

---

## 1. Executive Summary & Raw Requirements
<Ingested and normalized specification text and context>

## 2. Requirements Matrix
* **[REQ-01]**: <Atomic, unambiguous requirement statement>
* **[REQ-02]**: <Atomic, unambiguous requirement statement>

## 3. Architecture Grounding & Bootstrap Insights
* **Module Boundaries**: <Identified boundaries from .insight/bootstrap/>
* **Shared Patterns & Reusable Services**: <Existing services/utilities reused>

## 4. In-Scope Modules & File Targets
* `<file-path-1>` (Create: <purpose>)
* `<file-path-2>` (Modify: <changes required>)

## 5. Explicit Out-of-Scope (Scope Guard)
* <Excluded component or edge case 1>
* <Excluded component or edge case 2>

## 6. Architectural Invariants
* **[ARCH-01]**: <Mandatory architectural constraint or forbidden pattern>
* **[ARCH-02]**: <Boundary rule, e.g. layer encapsulation>

## 7. Multi-Lens Pre-Validation Verdicts
| Lens | Agent | Status | Findings / Remediation |
| :--- | :--- | :--- | :--- |
| **Zoom-Out & Simplicity** | `insight-zoom-out-reviewer` | PASSED | YAGNI, reuse, and TRIZ trade-offs verified |
| **Comprehension** | `insight-comprehension-reviewer` | PASSED | Self-containment and terminology clarity verified |
| **Design Critique** | `insight-design-critic` | PASSED | SOLID boundaries, state machines, and security verified |
| **Implementation Readiness** | `insight-readiness-reviewer` | PASSED | Concrete file targets, phasing, and test commands verified |
| **Structural Layout** | `insight-structural-reviewer` | PASSED | Heading symmetry, schemas, and Mermaid syntax verified |
| **Technical Style** | `insight-style-reviewer` | PASSED | Precision, consistent naming, and zero fluff verified |

## 8. Verification & Test Plan
* **Unit Tests**: `<test-path>` verifying `<criteria>`
* **Integration Tests**: `<test-command>`

## 9. Approval & Sign-Off Record
* **Sign-Off Status**: `Draft` | `Pending Approval` | `Approved` | `Superseded`
* **Approved By**: `<approver>`
* **Approved At**: `<iso-8601-timestamp>`
* **Git Commit Base**: `<base-commit-sha>`

---

## 10. Executable Agent Prompt Block

````markdown
```markdown
You are an expert autonomous software engineer assigned to implement feature `<feature-id>`.

### Context & Objectives
Implement the feature according to the specification and architectural boundaries established in this plan.

### Targeted Files
* Create: `<file-path-1>`
* Modify: `<file-path-2>`

### Requirements Checklist
- [ ] **[REQ-01]**: <Requirement statement>
- [ ] **[REQ-02]**: <Requirement statement>

### Architectural Invariants
- **[ARCH-01]**: <Constraint>
- **[ARCH-02]**: <Constraint>

### Execution Instructions
1. Inspect existing interfaces in `<file-path-2>`.
2. Implement changes following repository patterns.
3. Run verification suite: `<test-command>`.
4. Ensure zero regressions and all tests pass before completing.
```
````
