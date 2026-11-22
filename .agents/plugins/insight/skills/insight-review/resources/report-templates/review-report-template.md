# Diff-to-Plan Review: <Feature Name>

* **Feature ID:** `<feature-id>`
* **Diff Range / Commit:** `<head-sha-or-working-tree>`
* **Audit Timestamp:** `<iso-8601-timestamp>`
* **Overall Verdict:** **<PASSED | BLOCKED | WARNING>**

---

## 1. Executive Summary

| Category | 🔴 Blocker | 🟡 Major | 🟢 Nit | Status |
| :--- | :---: | :---: | :---: | :--- |
| **Spec Compliance ([REQ-xx])** | 0 | 0 | 0 | Full Coverage |
| **Architecture Invariants ([ARCH-xx])** | 0 | 0 | 0 | Compliant |
| **Security & Secrets** | 0 | 0 | 0 | Clean |
| **Code Style & Conventions** | 0 | 0 | 0 | Clean |
| **Total Findings** | **0** | **0** | **0** | **<Verdict>** |

---

## 2. Requirements Matrix Coverage

| Requirement Token | Status | Implementation Evidence (Files / Symbols) |
| :--- | :--- | :--- |
| **[REQ-01]** | Implemented | `src/service/order.ts` (`processOrder`) |
| **[REQ-02]** | Missing | *No corresponding implementation detected in diff* |

---

## 3. Scope Guard & Drift Analysis

* **Planned Modules Modified:** `<count>` files matching `plan.md` targets.
* **Unplanned / Out-of-Scope Files:** `<count>` files detected.
  * `<file-path>`: *Reason for flag (e.g. Scope creep vs legitimate helper).*

---

## 4. Architectural Invariants Compliance

* **[ARCH-01]**: Verified — <Evidence>.
* **[ARCH-02]**: Violated — <Description of violation in diff>.

---

## 5. Prioritized Remediation Tasks

### 🔴 Blocker Remediation Tasks
* **Task 1: <Title>**
  * **Location**: `<file-path>#L<line>`
  * **Problem**: <Description>
  * **Action**: <Deterministic fix>

---

### 🟡 Major Remediation Tasks
* **Task 1: <Title>**
  * **Location**: `<file-path>`
  * **Action**: <Description>

---

### 🟢 Nit Cleanup Tasks
* **Task 1**: `<file-path>`: <One-line suggestion>.

---

## 6. Proposed Living Micro-Patch (`plan.patch.md`)

```markdown
<!-- If legitimate scope changes or new helper targets were introduced, copy or apply this patch: -->
--- .insight/features/<feature-id>/plan.md
+++ .insight/features/<feature-id>/plan.md
@@ -15,4 +15,6 @@
 ## 4. In-Scope Modules & File Targets
 * src/service/order.ts (Modify)
+* src/service/helpers/order_calculator.ts (Create: internal calculation helper)
```

---

## 7. Executable Agent Prompt Block

````markdown
```markdown
You are an expert autonomous software engineer assigned to remediate review findings for feature `<feature-id>`.

### Mission
Resolve all uncompleted requirements and review findings documented below until the implementation diff cleanly passes verification.

### Remediation Backlog
- [ ] **Task 1: <Blocker / Missing Requirement Title>**
  - **Location**: `<file-path>#L<line>`
  - **Problem**: <Description of gap or violation>
  - **Required Action**: <Deterministic implementation instruction>
  - **Verification**: `<test-command>`

- [ ] **Task 2: <Major Finding Title>**
  - **Location**: `<file-path>`
  - **Required Action**: <Deterministic fix>
  - **Verification**: `<test-command>`

### Verification Commands
Execute the following verification commands to ensure zero regressions:
```bash
<verification-test-command>
```
```
````
