# Insight: Autonomous Code Governance & Specification Lifecycle

Insight is an environment-agnostic code governance platform bridging high-level specifications and codebase implementations through grounded contracts and divergence auditing.

## Capabilities

- **/insight-bootstrap**: Conducts automated architectural reviews across codebase solutions, generating 1:1 mirrored architecture dossiers (file tables, public API signatures, invariants, side effects, Mermaid diagrams) under `.insight/bootstrap/<path>/README.md` and `repository-map.json` with zero pollution of solution source directories. Includes interactive scope grilling.
- **/insight-plan**: Grounded plan synthesis from specifications, Jira tickets, or doc folders. Automatically provisions architecture bootstrap if missing, executes confidence-gated alignment probing, conducts multi-lens pre-validation, and compiles strictly ONE comprehensive `plan.md` (without YAML frontmatter) concluding with a 1-click Executable Agent Prompt Block.
- **/insight-review**: Comprehensive diff-to-plan audit comparing current git changes against an approved `plan.md`. Evaluates 4 parallel lenses in-memory and outputs strictly one comprehensive report (`.insight/features/<feature-id>/review.md`) concluding with an Executable Agent Prompt Block with zero intermediate markdown files.

## Architecture

All governance assets are organized project-locally in `.insight/`:
```text
.insight/
├── bootstrap/                        # Codebase maps and mirrored component dossiers
├── architecture/                     # Central baselines and architectural standards
├── standards/                        # Coding conventions and review rubrics
└── features/<feature-id>/            # Per-feature governance capsules
    ├── plan.md                       # Single comprehensive contract & executable agent prompt
    ├── review.md                     # Single comprehensive diff review & remediation prompt
    └── plan.patch.md                 # (Optional) Proposed living micro-patch
```

## Diff Audit Lenses

When executing `/insight-review`, the engine slices git diffs and coordinates 4 parallel auditors in memory:
1. **Spec Compliance**: Checks fulfillment of `[REQ-xx]` requirements and flags unauthorized scope creep.
2. **Architecture Boundaries**: Validates module encapsulation and adherence to `[ARCH-xx]` invariants.
3. **Security & Secrets**: Scans for leaked keys, injection vulnerabilities, and unsanitized data sinks.
4. **Clean Code & Conventions**: Enforces naming idioms, formatting, and repository lint standards.

Findings are consolidated into a single actionable triage report categorized as 🔴 Blocker, 🟡 Major, or 🟢 Nit, concluding with an Executable Agent Prompt Block for remediation.

## Interface
- Public Commands & Skills:
  - `/insight-bootstrap`: [SKILL.md](./skills/insight-bootstrap/SKILL.md) - Reviews solution architecture and creates 1:1 mirrored comprehensive dossiers under `.insight/bootstrap/`.
  - `/insight-plan`: [SKILL.md](./skills/insight-plan/SKILL.md) - Synthesizes grounded implementation plans from specifications and documents under `.insight/features/<id>/plan.md`.
  - `/insight-review`: [SKILL.md](./skills/insight-review/SKILL.md) - Performs parallel 4-lens diff-to-plan audits generating `.insight/features/<id>/review.md`.
- Subdirectories & Components:
  - `skills/insight-bootstrap`: [SKILL.md](./skills/insight-bootstrap/SKILL.md)
  - `skills/insight-plan`: [SKILL.md](./skills/insight-plan/SKILL.md)
  - `skills/insight-review`: [SKILL.md](./skills/insight-review/SKILL.md)
  - `agents`: Multi-lens auditor personas (`insight-spec-auditor`, `insight-architecture-auditor`, `insight-security-auditor`, `insight-clean-code-auditor`, `insight-orchestrator`, `insight-report-synthesizer`, `insight-plan-synthesizer`).
  - `rules`: Governance policy constraints defined in [AGENTS.md](./rules/AGENTS.md).

## Invariants
- `[INSIGHT-INV-01]` Local-First Partitioning: All governance artifacts are strictly confined to project-local `.insight/` root directory.
- `[INSIGHT-INV-02]` Immutable Contract: `plan.md` acts as authoritative contract and contains zero YAML frontmatter.
- `[INSIGHT-INV-03]` Authoritative Markdown Contract: Feature contracts reside exclusively in `plan.md` without sidecar JSONs (`manifest.json`, `pre-validation.json`) or separate spec files.
- `[INSIGHT-INV-04]` Single Diff Report & Agent Reusability: Review audits produce strictly ONE consolidated report (`review.md`) ending with an Executable Agent Prompt Block.
- `[INSIGHT-INV-05]` Credential Isolation: Never commit API keys, tokens, or credentials to capsule or configuration files.

## Side Effects
- Writes feature capsule contracts and reviews to `.insight/features/<feature-id>/`.
- Reads git diffs via `git diff HEAD` or `git diff <base>...HEAD`.

## Verification
- Run: `rtk git status`
