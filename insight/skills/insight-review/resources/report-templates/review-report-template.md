# Diff-to-Plan Review Report: <Feature Name>

* **Feature ID:** `<feature-id>`
* **Target Plan Hash:** `<plan-hash>`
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
 ## 2. In-Scope Modules & File Targets
 * src/service/order.ts (Modify)
+* src/service/helpers/order_calculator.ts (Create: internal calculation helper)
```
