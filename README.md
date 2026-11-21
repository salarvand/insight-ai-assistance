# Assistance Repository Blueprint

## System Overview
Repository blueprint for the Insight Code Governance and Specification Lifecycle platform. The system coordinates autonomous plan synthesis from requirements and multi-lens code divergence auditing against approved architectural contracts.

## Subdirectories & System Boundaries
- **insight**: [insight/README.md](./insight/README.md) - Core Antigravity plugin bundle providing `/insight-bootstrap`, `/insight-plan`, and `/insight-review` workflows, subagent personas, and governance rules.
- **docs**: High-level system design documents, proposals, and review synthesis reports ([Design Sitemap](./docs/designs/SITEMAP.md)).

## Global Invariants
- **Local-First Boundary**: Governance state and feature capsules reside strictly in `.insight/features/<feature-id>/`.
- **Contract Immutability**: All functional code implementations must be grounded in an approved `plan.md` verified by cryptographic digest in `manifest.json`.
- **Zero Diff Leakage**: Diff auditing must synthesize findings in memory and emit strictly a single consolidated `review_report.md`.
- **VCS & Credential Isolation**: Automated agent workflows do not perform untracked git commits or store sensitive credentials in workspace files.

## Global Side Effects
- File creation and updates within `.insight/features/` during feature planning and review runs.
- Execution of read-only git diff queries against repository branches.

## System Verification
- Run: `rtk git status`
