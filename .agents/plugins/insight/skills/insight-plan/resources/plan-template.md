---
insight_schema: "1.0.0"
feature_id: "<feature-id>"
standards_version: "1.0.0"
source: "<jira-key-or-doc-path>"
spec_hash: "<sha256-digest-of-spec>"
status: "draft"
---

# Feature Implementation Plan: <Feature Title>

## 1. Requirements Matrix
* **[REQ-01]**: <Atomic, unambiguous requirement statement>
* **[REQ-02]**: <Atomic, unambiguous requirement statement>

## 2. In-Scope Modules & File Targets
* `<file-path-1>` (Create: <purpose>)
* `<file-path-2>` (Modify: <changes required>)

## 3. Explicit Out-of-Scope (Scope Guard)
* <Excluded component or edge case 1>
* <Excluded component or edge case 2>

## 4. Architectural Invariants
* **[ARCH-01]**: <Mandatory architectural constraint or forbidden pattern>
* **[ARCH-02]**: <Boundary rule, e.g. layer encapsulation>

## 5. Verification & Test Plan
* **Unit Tests**: `<test-path>` verifying `<criteria>`
* **Integration Tests**: `<test-command>`
