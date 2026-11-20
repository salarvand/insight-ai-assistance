# Goldfish Review Report: Implementation Readiness & Codebase Details Audit

**Target:** `f:/Lab/Trade/03/design_draft.md` (`Lines 312-468`)
**Standards:** `resources/document_standards/implementation-readiness-standard.md`
**Context:** `f:/Lab/Trade/03/concepts_brief.md`

## Reviewer Status

| Reviewer | Status |
| --- | --- |
| `egm-implementation-readiness` | completed |
| `egm-codebase-details` | completed |
| `egm-style` | completed |

---

## Prioritized Findings (Blockers -> Major -> Nits)

### Missing Infrastructure, Tooling & Configuration Manifests - Severity: Blocker
* **Reviewer Lens:** `egm-implementation-readiness`
* **Affected Scope:** Lines 316-323, 440-456
* **Discrepancy Description**: The plan mandates building to `dist/`, linting with zero warnings, and achieving 85% branch coverage with Vitest, but omits essential config files (`vitest.config.ts`, `eslint.config.js`, `.prettierrc`, and `.insightignore`) from the Target Files list.
* **Rationale & Recommendation**: Add `vitest.config.ts`, `eslint.config.js`, `.prettierrc`, and `.insightignore` as explicit targets in the file creation plan with defined settings.

### Contradictory Build Command vs. Binary Output Configuration - Severity: Blocker
* **Reviewer Lens:** `egm-codebase-details`
* **Affected Scope:** Lines 320-327, 440-445
* **Discrepancy Description**: Line 322 maps outputs to `dist/`, yet the build verification plan (line 442) specifies `tsc --noEmit`, which suppresses code emission and generates no build artifacts. Furthermore, no `bin` field or compilation target is defined for `src/cli/index.ts`.
* **Rationale & Recommendation**: Split type-checking (`tsc --noEmit`) from build compilation (`tsc` or `tsup`), configure `dist/cli/index.js` as the output, and declare `"bin": { "insight": "./dist/cli/index.js" }` in `package.json`.

### Architectural Contradiction: Zero-Framework Tenet vs. `@antigravity/sdk` Coupling - Severity: Blocker
* **Reviewer Lens:** `egm-codebase-details`
* **Affected Scope:** Lines 318, 372-379
* **Discrepancy Description**: Lines 8-10, 63, and 268 mandate strict zero-framework branding and vendor neutrality, yet Line 318 declares `@antigravity/sdk` as a direct runtime dependency in `package.json` and couples `ElephantSynthesizer` directly to vendor session management.
* **Rationale & Recommendation**: Abstract orchestration behind a vendor-neutral interface (`IOrchestrationProvider`) or clarify runtime encapsulation to prevent framework leakage.

### Missing Repository Initialization Command (`insight init`) - Severity: Blocker
* **Reviewer Lens:** `egm-implementation-readiness`
* **Affected Scope:** Lines 324-331, 364-367
* **Discrepancy Description**: CLI commands define `plan`, `approve`, `audit`, `patch`, and `check`, but omit `insight init`. There is no mechanism or command handler to scaffold `.insight/` or populate initial bootstrap maps (`.insight/bootstrap/repository-map.json`).
* **Rationale & Recommendation**: Add `src/cli/commands/init.ts` (`insight init`) to scaffold the repository directory layout and bootstrap codebase baselines.

### Missing Modular Auditor and Pre-Validation Lens Submodules - Severity: Major
* **Reviewer Lens:** `egm-codebase-details`
* **Affected Scope:** Lines 376-379, 404-407
* **Discrepancy Description**: Dispatched subagents (3 pre-validation lenses and 4 audit lenses) have no dedicated files for prompts, rubrics, or schemas, leaving them monolithically embedded inside dispatcher classes.
* **Rationale & Recommendation**: Add modular target files under `src/audit/auditors/` and `src/orchestration/lenses/` for each distinct evaluation lens.

### Incomplete Unit Test Suite Coverage - Severity: Major
* **Reviewer Lens:** `egm-implementation-readiness`
* **Affected Scope:** Lines 416-435, 447-451
* **Discrepancy Description**: Only 5 test files are defined for 25 source files. Critical modules—`diff_chunker.ts`, `consensus_gater.ts`, `synthesizer.ts`, `schema.ts`, and all VCS adapters—have no unit tests, making the required 85% branch coverage unachievable.
* **Rationale & Recommendation**: Add unit test specifications for `diff_chunker.test.ts`, `consensus_gater.test.ts`, `synthesizer.test.ts`, `config_schema.test.ts`, and `vcs_adapters.test.ts`.

### Undefined Cross-Platform Tree-Sitter Grammars & Binary Strategy - Severity: Major
* **Reviewer Lens:** `egm-codebase-details`
* **Affected Scope:** Lines 318, 369-371
* **Discrepancy Description**: Line 318 specifies generic `tree-sitter & language parsers` without pinning concrete packages (`tree-sitter-typescript`, `tree-sitter-python`). Native C/C++ node-gyp bindings frequently fail across OS boundaries (e.g., Windows/CI).
* **Rationale & Recommendation**: Use `web-tree-sitter` with pre-compiled WASM grammars or pin exact prebuilt native bindings.

### Missing Topological Phasing and Implementation Milestones - Severity: Major
* **Reviewer Lens:** `egm-implementation-readiness`
* **Affected Scope:** Lines 314-436
* **Discrepancy Description**: Files 1 through 30 are listed flatly with no execution order or milestone staging. Downstream components (CLI handlers) cannot be implemented or validated before schemas and core domain engines exist.
* **Rationale & Recommendation**: Group target files into phased milestones: Phase 1 (Foundation & Schemas), Phase 2 (Ingestion & AST Slicing), Phase 3 (Orchestration & Audit), Phase 4 (CLI & Adapters), and Phase 5 (E2E Verification).

### Missing Bitbucket SDK Dependency Specification - Severity: Nit
* **Reviewer Lens:** `egm-codebase-details`
* **Affected Scope:** Lines 318, 396-399
* **Discrepancy Description**: Line 398 targets Bitbucket Cloud REST API 2.0 via `bitbucket_adapter.ts`, but `package.json` specifies client libraries only for GitHub and GitLab.
* **Rationale & Recommendation**: Declare `bitbucket` SDK or note the use of direct `axios` REST calls in `package.json`.

### Inconsistent Patch Artifact Nomenclature - Severity: Nit
* **Reviewer Lens:** `egm-style`
* **Affected Scope:** Line 342 vs. Line 36
* **Discrepancy Description**: Line 36 names the diff capture `diff-audit.patch`, while lines 115, 166, and 342 reference `plan.patch.md`.
* **Rationale & Recommendation**: Standardize on `plan.patch.md` for living micro-patches and `diff-audit.patch` for diff snapshots.

### Omission of Shebang and Executable Permissions for CLI Binary - Severity: Nit
* **Reviewer Lens:** `egm-codebase-details`
* **Affected Scope:** Lines 324-327
* **Discrepancy Description**: `src/cli/index.ts` is designated as the CLI entry point but lacks mention of the `#!/usr/bin/env node` shebang and Unix executable flag requirements.
* **Rationale & Recommendation**: Add the shebang requirement to `src/cli/index.ts` documentation.
