# Insight Governance Rules

These rules apply whenever working within projects utilizing the Insight governance framework:

1. **Local-First Partitioning**:
   - Store all project governance artifacts strictly within the `.insight/` root directory.
   - Partition feature work under `.insight/features/<feature-id>/`.
   - Feature IDs must strictly follow lowercase kebab-case: `^[a-z0-9]+(-[a-z0-9]+)*$`.
   - Capsules contain strictly authoritative markdown documents: `plan.md` and `review.md` (and optional `plan.patch.md`). No sidecar JSONs (`manifest.json`, `pre-validation.json`) or separate spec files (`spec.md`).

2. **Authoritative Contract & Sign-Off**:
   - `plan.md` serves as the single authoritative contract before code implementation.
   - `plan.md` is structured exclusively with clean Markdown sections (zero YAML frontmatter).
   - Approval metadata (`Status`, `Approved By`, `Approved At`, `Git Commit Base`) and multi-lens pre-validation verdicts reside directly in dedicated Markdown sections of `plan.md`.
   - Valid status values: `Draft`, `Pending Approval`, `Approved`, `Superseded`.
   - `plan.md` concludes with a copy-pasteable Executable Agent Prompt Block containing complete implementation instructions for autonomous coding agents.

3. **Multi-Lens Finding Severity Standards**:
   - 🔴 **Blocker**: Architectural violations, contract breaking changes, security vulnerabilities, or missing prerequisites that halt progress.
   - 🟡 **Major**: Significant deviations, dead abstractions, or standards drift that require remediation before merge.
   - 🟢 **Nit**: Minor stylistic, naming, or readability improvements that do not affect functionality.

4. **Single Review Report & Remediation Contract**:
   - Diff-to-plan audits produce strictly ONE comprehensive report: `review.md`.
   - Intermediate markdown review files must never be persisted to disk.
   - `review.md` concludes with a copy-pasteable Executable Agent Prompt Block containing deterministic tasks, affected files, and verification commands for downstream remediation agents.

5. **Credential Isolation**:
   - Never commit API keys, tokens, or personal access tokens into `.insight/config.json` or any capsule file.
   - Use environment variables (`INSIGHT_*`) or user-level config (`~/.insight/credentials`) for authentication.
