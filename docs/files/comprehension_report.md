# Comprehension Test Report: `design_draft.md`

## 1. Paraphrase: FeatureRange (Lines 1–311)

### What this proposes
Insight proposes an environment-agnostic code governance platform and CLI (`insight`) that enforces a two-phase specification lifecycle across local workstations and remote CI/CD pipelines (GitHub Actions, GitLab CI, Bitbucket Pipelines). First, it converts external specifications (Jira tickets or local markdown) and repository bootstrap maps into a machine-validated, human-approved implementation plan (`.insight/features/<feature-id>/plan.md`). Second, it evaluates code diffs against this approved plan and repository standards using isolated, multi-lens audit reviewers with an adversarial challenge gate for blockers, while supporting living micro-patches (`plan.patch.md`) to absorb legitimate implementation changes without restarting full review cycles.

### How the existing system works, per this document
Existing automated code review relies on generic LLM bots that analyze pull request diffs without context from authoritative business specifications or acceptance criteria, producing noisy, subjective, and hallucinated comments. Architectural mismatches and unapproved deviations are detected late in the development cycle after code is written and a PR is opened, resulting in high sunk costs and review churn. Furthermore, current systems lack an immutable, repository-native historical audit record linking issue tickets, technical plans, and verified code diffs.

---

## 2. Paraphrase: DetailedRange (Lines 312–468)

### What this proposes
The detailed plan proposes building `@insight/core` as a TypeScript Node.js package providing a CLI binary (`insight`) with five commands (`plan`, `approve`, `audit`, `patch`, `check`) orchestrated through `@antigravity/sdk`. It specifies discrete modules to ingest Jira and Markdown specifications, parse codebase bootstrap maps, slice AST symbol graphs via Tree-sitter, dispatch multi-lens evaluation subagents for plan pre-validation and diff auditing, challenge blockers through an adversarial validator, and interface with Git, GitHub, GitLab, and Bitbucket. A comprehensive verification suite confirms system integrity through Vitest unit tests, CLI sandbox end-to-end integration tests, and simulated CI webhook runners.

### How the existing system works, per this document
The document describes no existing codebase or components; the project starts from an uninitialized state where all files (`package.json`, CLI handlers, adapters, and schemas) must be created from scratch. It assumes developers currently lack unified local and CI governance tooling, requiring the new implementation to introduce all abstractions, data schemas, and lifecycle state transitions.

---

## 3. Prioritized Findings

### 🔴 Blocker Findings

#### Finding 1: Undefined Internal Framework Terminology & Metaphors ("Elephant", "Goldfish", "EGM")
*   **Severity**: Blocker
*   **Affected Scope**: Lines 86, 238, 330, 372–375, 404, 466, 468
*   **Discrepancy Description & Rationale**: The document explicitly mandates in Alternative B (Line 268) that the tool operate with "zero framework branding in user-facing configurations, paths, or schemas." However, the design repeatedly relies on undefined internal metaphors without technical definitions:
    *   `Elephant Plan Synthesizer` / `ElephantSynthesizer` (Lines 86, 330, 372): Not defined anywhere. A reader cannot determine what an "Elephant" synthesizer is or how it differs from a standard planner.
    *   `src/audit/goldfish_swarm.ts` (Line 404): Abruptly introduced without explanation, conflicting with earlier nomenclature ("Multi-Lens Audit Swarm" / "StatelessAuditor").
    *   `Re-grill` / `interactive grilling` (Lines 238, 375): Colloquial jargon used as a formal system state without an operational definition.
    *   `EGM` (Lines 466, 468): Undefined acronym.

#### Finding 2: Unstated Provenance and Generation of `.insight/bootstrap/` Codebase Maps
*   **Severity**: Blocker
*   **Affected Scope**: Lines 13, 29, 52, 81, 127–129, 330, 364–367
*   **Discrepancy Description & Rationale**: The entire architecture assumes pre-computed repository maps (`.insight/bootstrap/repository-map.json` and `component-boundaries.md`) exist to avoid global AST parsing. However, the document never specifies how these bootstrap maps are generated, who creates them, what tool or command produces them (no `insight init` or `insight bootstrap` command exists in Lines 324–347), or how they stay synchronized with codebase changes.

#### Finding 3: Missing AI Model Provider Configuration & Authentication Architecture
*   **Severity**: Blocker
*   **Affected Scope**: Lines 18, 22, 90, 101–109, 292–295, 318, 374, 378, 406
*   **Discrepancy Description & Rationale**: The platform is powered by LLM agents for plan synthesis, pre-validation, diff auditing, and consensus challenges. However, the document never states which LLMs are used (e.g., Anthropic, OpenAI, local models), what token limits apply to models, or how API keys/credentials are configured. Line 318 lists `@antigravity/sdk (orchestration runtime)`, but this is an unlinked, undefined external dependency with no schema fields in `.insight/config.json` for model credentials.

#### Finding 4: Infeasible Synchronous CI Wait Model for PR Sign-Off (`insight check` vs. `/insight approve`)
*   **Severity**: Blocker
*   **Affected Scope**: Lines 60–65 (CUJ 3), 91, 146–149, 345–347
*   **Discrepancy Description & Rationale**: CUJ 3 (Line 64) asserts that `insight check` in CI "posts a sticky comment with the synthesized plan draft, and waits for authorized reviewer sign-off via PR comment `/insight approve` before permitting merge." Ephemeral CI jobs (GitHub Actions, GitLab CI, Bitbucket Pipelines) cannot stay alive waiting for human comments without timing out and wasting runner minutes. The document fails to define the asynchronous webhook listener/bot architecture that receives `/insight approve`, the authorization engine verifying who may sign off, or how approval artifacts are committed back to the Git branch.

---

### 🟡 Major Findings

#### Finding 5: Undefined Decision Boundary Between "Legitimate Drift" and Scope Creep
*   **Severity**: Major
*   **Affected Scope**: Lines 32, 115, 159, 165–168, 245–247, 341–343, 414
*   **Discrepancy Description & Rationale**: Line 159 defines `SpecComplianceAuditor` to flag "scope creep (coded but unplanned)", while Line 166 states that the Living Micro-Patch engine generates `plan.patch.md` when code "legitimately departs from the approved plan." The document provides no criteria, heuristic, or algorithmic mechanism to differentiate between an unauthorized scope creep violation and a legitimate departure eligible for micro-patching.

#### Finding 6: Omission of Pre-Flight Secret Scrubber from Detailed Implementation
*   **Severity**: Major
*   **Affected Scope**: Line 294 vs. Lines 314–436
*   **Discrepancy Description & Rationale**: Section "Non-Functional Requirements" (Line 294) mandates an automated regex and AST secret sanitizer to strip API keys, tokens, and PII before dispatching code to LLMs. However, the Detailed Implementation Plan (Target Files 1–30) contains no component, module, or test for secret scrubbing.

#### Finding 7: Ambiguous Cryptographic Specification for `manifest.json` Signatures
*   **Severity**: Major
*   **Affected Scope**: Line 295 vs. Lines 180, 213–214, 334, 342
*   **Discrepancy Description & Rationale**: Line 295 specifies that feature approvals and audit verdicts are signed with "SHA-256 HMAC digests in `manifest.json`". HMAC requires a secret shared key, but the document mentions only standard SHA-256 content hashes (`spec_hash`, `plan_hash`) in the schemas and command handlers. If HMAC is intended, key distribution, rotation, and verification across local and CI environments are completely omitted.

#### Finding 8: Magic Resolution of `<feature-id>` from CLI Flags
*   **Severity**: Major
*   **Affected Scope**: Lines 50–52, 177, 330
*   **Discrepancy Description & Rationale**: In CUJ 1, executing `insight plan --jira PROJ-102` on branch `feature/order-stream` generates `.insight/features/order-stream/plan.md`. The design never defines how `<feature-id>` is derived (whether inferred from the current Git branch name, extracted from Jira ticket slugs, or passed via an explicit flag), nor what happens if a branch name does not adhere to conventions or is run on detached HEAD.

#### Finding 9: Hand-Waving Alignment Confidence Metric and Architectural Blast Radius
*   **Severity**: Major
*   **Affected Scope**: Lines 88, 133, 374
*   **Discrepancy Description & Rationale**: Line 133 specifies that `ConfidenceGatedProber` computes an Alignment Confidence Score ($0 \le S \le 100$) and triggers questions if $S < 90$ or "high architectural blast radius exists". The document defines no mathematical formula, AST metric, or dependency graph heuristic for calculating $S$ or measuring "blast radius".

---

### 🟢 Nit Findings

#### Finding 10: Language Support Discrepancy (Generic Claim vs. TypeScript/Python Hardcoding)
*   **Severity**: Nit
*   **Affected Scope**: Line 11 vs. Line 370
*   **Discrepancy Description & Rationale**: Line 11 claims the platform is "environment-agnostic", but Line 370 restricts `SymbolGraphSlicer` to "typescript/python stubs". Scope boundaries for other languages supported by Tree-sitter (Go, Java, Rust) should be clarified.

#### Finding 11: Unexplained Local Subagent Sandbox Isolation
*   **Severity**: Nit
*   **Affected Scope**: Line 293
*   **Discrepancy Description & Rationale**: Line 293 mandates a "Zero-Exfiltration Sandbox" with network egress disabled during diff audits. The technical plan describes a Node.js CLI without specifying how local OS network namespace isolation or container sandboxing is executed without Docker.

#### Finding 12: Terminology Glitch ("Stretches")
*   **Severity**: Nit
*   **Affected Scope**: Line 138
*   **Discrepancy Description & Rationale**: Line 138 states `ApprovalManager` "Stretches the sealed plan with frontmatter metadata", which appears to be a typographic error for "enriches" or "augments".
