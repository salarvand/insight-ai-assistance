# Insight Governance Rules

These rules apply whenever working within projects utilizing the Insight governance framework:

1. **Local-First Partitioning**:
   - Store all project governance artifacts strictly within the `.insight/` root directory.
   - Partition feature work under `.insight/features/<feature-id>/`.
   - Feature IDs must strictly follow lowercase kebab-case: `^[a-z0-9]+(-[a-z0-9]+)*$`.

2. **Immutable Contract & Sign-Off**:
   - `plan.md` serves as the authoritative contract before code implementation.
   - `plan_hash` must be computed exclusively over the normalized Markdown body (excluding YAML frontmatter).
   - Approval metadata (`approved_by`, `approved_at`, `commit_sha`, `status`) must reside in `manifest.json`.
   - Valid status values: `draft`, `pending_approval`, `approved`, `superseded`.

3. **Multi-Lens Finding Severity Standards**:
   - 🔴 **Blocker**: Architectural violations, contract breaking changes, security vulnerabilities, or missing prerequisites that halt progress.
   - 🟡 **Major**: Significant deviations, dead abstractions, or standards drift that require remediation before merge.
   - 🟢 **Nit**: Minor stylistic, naming, or readability improvements that do not affect functionality.

4. **Credential Isolation**:
   - Never commit API keys, tokens, or personal access tokens into `.insight/config.json` or any capsule file.
   - Use environment variables (`INSIGHT_*`) or user-level config (`~/.insight/credentials`) for authentication.
