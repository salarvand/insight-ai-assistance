# Implementation Readiness Standard

The Implementation Readiness review evaluates whether a specification is fully actionable for an implementer (human engineer or autonomous coding agent) without requiring further design decisions.

## Core Evaluation Dimensions

1. **Exhaustive Target Files List**:
   - Is every file to be created, modified, or deleted listed explicitly with relative/absolute paths?
   - Are configuration manifests (`package.json`, `tsconfig.json`, linters) included?

2. **Topological Phasing & Milestones**:
   - Are files and tasks grouped into dependent phases (e.g. Schemas -> Core Domain -> CLI -> Adapters -> Tests)?
   - Can each milestone be independently compiled and verified?

3. **Deterministic Verification Strategy**:
   - Are explicit commands provided for build (`npm run build`), lint, unit tests, and E2E validation?
   - Do commands match expected tools and directory layouts?

4. **Codebase Details & Compatibility**:
   - Are package dependencies, WASM/native bindings, and cross-platform behaviors accounted for?
   - Are symbol names and type interfaces compatible with existing codebase types?

## Severity Grading
- 🔴 **Blocker**: Missing configuration files, contradictory build commands, or missing core interfaces.
- 🟡 **Major**: Incomplete test coverage targets, flat unphased file lists, or missing submodules.
- 🟢 **Nit**: Missing shebangs, script shortcuts, or minor package declarations.
