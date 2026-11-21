# Insight: Autonomous Code Governance & Specification Lifecycle

Insight is an environment-agnostic code governance platform bridging high-level specifications and codebase implementations through grounded contracts and divergence auditing.

## Capabilities

- **/insight-bootstrap**: Conducts automated architectural reviews across codebase solutions, generating 1:1 mirrored architecture dossiers (file tables, public API signatures, invariants, side effects, Mermaid diagrams) under `.insight/bootstrap/<path>/README.md` and `repository-map.json` with zero pollution of solution source directories.
- **/insight-plan**: Grounded plan synthesis from specifications, Jira tickets, or doc folders, incorporating codebase comprehension, confidence-gated alignment probing, multi-lens pre-validation, and cryptographic manifest sign-off.
- **/insight-review**: Comprehensive diff-to-plan audit comparing current git changes against an approved `plan.md`. Evaluates 4 parallel lenses in-memory and outputs strictly one comprehensive report (`.insight/features/<feature-id>/review_report.md`) with zero intermediate markdown files.

## Architecture

All governance assets are organized project-locally in `.insight/`:
```text
.insight/
├── bootstrap/                        # Codebase maps and boundary definitions
├── architecture/                     # Central baselines and architectural standards
├── standards/                        # Coding conventions and review rubrics
└── features/<feature-id>/            # Per-feature governance capsules
    ├── spec.md                       # Normalized requirements
    ├── plan.md                       # Machine-validated, human-approved contract
    ├── pre-validation.json           # Pre-flight verdicts
    ├── manifest.json                 # Sign-off signatures and SHA-256 digests
    ├── review_report.md              # Single comprehensive diff-to-plan audit report
    └── plan.patch.md                 # (Optional) Proposed living micro-patch
```

## Diff Audit Lenses

When executing `/insight-review`, the engine slices git diffs and coordinates 4 parallel auditors in memory:
1. **Spec Compliance**: Checks fulfillment of `[REQ-xx]` requirements and flags unauthorized scope creep.
2. **Architecture Boundaries**: Validates module encapsulation and adherence to `[ARCH-xx]` invariants.
3. **Security & Secrets**: Scans for leaked keys, injection vulnerabilities, and unsanitized data sinks.
4. **Clean Code & Conventions**: Enforces naming idioms, formatting, and repository lint standards.

Findings are consolidated into a single actionable triage report categorized as 🔴 Blocker, 🟡 Major, or 🟢 Nit.

## Interface
- Public Commands & Skills:
  - `/insight-bootstrap`: [SKILL.md](./skills/insight-bootstrap/SKILL.md) - Reviews solution architecture and creates 1:1 mirrored comprehensive dossiers under `.insight/bootstrap/`.
  - `/insight-plan`: [SKILL.md](./skills/insight-plan/SKILL.md) - Synthesizes grounded implementation plans from specifications and documents under `.insight/features/<id>/`.
  - `/insight-review`: [SKILL.md](./skills/insight-review/SKILL.md) - Performs parallel 4-lens diff-to-plan audits generating `.insight/features/<id>/review_report.md`.
- Subdirectories & Components:
  - `skills/insight-bootstrap`: [SKILL.md](./skills/insight-bootstrap/SKILL.md)
  - `skills/insight-plan`: [SKILL.md](./skills/insight-plan/SKILL.md)
  - `skills/insight-review`: [SKILL.md](./skills/insight-review/SKILL.md)
  - `agents`: Multi-lens auditor personas (`insight-spec-auditor`, `insight-architecture-auditor`, `insight-security-auditor`, `insight-clean-code-auditor`, `insight-orchestrator`).
  - `rules`: Governance policy constraints defined in [AGENTS.md](./rules/AGENTS.md).

## Invariants
- `[INSIGHT-INV-01]` Local-First Partitioning: All governance artifacts are strictly confined to project-local `.insight/` root directory.
- `[INSIGHT-INV-02]` Immutable Contract: `plan.md` acts as authoritative contract; `plan_hash` is computed exclusively over normalized Markdown body.
- `[INSIGHT-INV-03]` Capsule Sign-Off: Approval metadata (`approved_by`, `approved_at`, `commit_sha`, `status`) must reside in `manifest.json`.
- `[INSIGHT-INV-04]` Single Diff Report: Review audits produce strictly ONE consolidated report (`review_report.md`) with zero intermediate markdown leakage.
- `[INSIGHT-INV-05]` Credential Isolation: Never commit API keys, tokens, or credentials to capsule or configuration files.

## Side Effects
- Writes feature capsule files and plans to `.insight/features/<feature-id>/`.
- Reads git diffs via `git diff HEAD` or `git diff <base>...HEAD`.

## Verification
- Run: `rtk git status`

