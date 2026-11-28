# Insight: Autonomous Code Governance & Specification Lifecycle

Insight is an environment-agnostic Antigravity plugin bundle bridging high-level specifications and codebase implementations through grounded contracts and parallel diff auditing.

## Capabilities

- **`/insight-bootstrap`**: Conducts automated architectural reviews across codebase solutions, generating 1:1 mirrored architecture dossiers (file tables, public API signatures, invariants, side effects, Mermaid diagrams) under `.insight/bootstrap/<path>/README.md` and `repository-map.json` with zero modification of source directories. Includes interactive scope probing (`ask_question`) and >15 directory safety gates.
- **`/insight-plan`**: Grounded plan synthesis from specifications, Jira tickets, or doc folders. Automatically provisions architecture bootstrap if missing, executes confidence-gated alignment probing ($S < 90$), runs **6-lens in-memory pre-validation**, and compiles strictly ONE pure-Markdown `plan.md` (zero YAML frontmatter, zero sidecar JSONs) concluding with an Executable Agent Prompt Block.
- **`/insight-review`**: Diff-to-plan audit comparing working tree changes (`git diff HEAD` + untracked files) or branch diffs against an approved `plan.md`. Evaluates **4 parallel lenses in memory**, challenges blockers with AST verification, and outputs strictly one report (`.insight/features/<feature-id>/review.md`) concluding with an Executable Agent Prompt Block.

## Architecture

All governance assets are organized project-locally in `.insight/`:

```text
.insight/
├── bootstrap/                        # Codebase maps and mirrored component dossiers
│   ├── README.md
│   ├── repository-map.json
│   └── <rel_path>/README.md
├── architecture/                     # (Optional) Custom boundary baselines (boundaries.json)
├── standards/                        # (Optional) Custom conventions (coding-conventions.md)
└── features/<feature-id>/            # Per-feature governance capsules
    ├── plan.md                       # Single comprehensive contract & executable agent prompt
    ├── review.md                     # Single comprehensive diff review & remediation prompt
    └── plan.patch.md                 # (Optional) Proposed living micro-patch
```

## Multi-Lens Validation & Audit

### Plan Pre-Validation (`/insight-plan`)
1. **Zoom-Out & Simplicity** ([`insight-zoom-out-reviewer`](./agents/insight-zoom-out-reviewer.md))
2. **Comprehension** ([`insight-comprehension-reviewer`](./agents/insight-comprehension-reviewer.md))
3. **Design Critique** ([`insight-design-critic`](./agents/insight-design-critic.md))
4. **Implementation Readiness** ([`insight-readiness-reviewer`](./agents/insight-readiness-reviewer.md))
5. **Structural Layout** ([`insight-structural-reviewer`](./agents/insight-structural-reviewer.md))
6. **Technical Style** ([`insight-style-reviewer`](./agents/insight-style-reviewer.md))

### Diff Audit Lenses (`/insight-review`)
1. **Spec Compliance** ([`insight-spec-auditor`](./agents/insight-spec-auditor.md)): Checks `[REQ-xx]` fulfillment and flags unauthorized scope creep.
2. **Architecture Boundaries** ([`insight-architecture-auditor`](./agents/insight-architecture-auditor.md)): Validates module encapsulation and adherence to `[ARCH-xx]` invariants.
3. **Security & Secrets** ([`insight-security-auditor`](./agents/insight-security-auditor.md)): Scans for leaked keys, injection vulnerabilities, and unsanitized data sinks.
4. **Clean Code & Conventions** ([`insight-clean-code-auditor`](./agents/insight-clean-code-auditor.md)): Enforces repository lint/style standards and optional `.insight/standards/coding-conventions.md`.

Findings are consolidated into a single triage report categorized as `🔴 Blocker`, `🟡 Major`, or `🟢 Nit`, concluding with an Executable Agent Prompt Block for remediation.

## Interface & Components

- **Manifest**: [plugin.json](./plugin.json) (v0.4.0, [logo.svg](./assets/logo.svg))
- **Skills**:
  - `/insight-bootstrap`: [SKILL.md](./skills/insight-bootstrap/SKILL.md) ([templates.md](./skills/insight-bootstrap/references/templates.md))
  - `/insight-plan`: [SKILL.md](./skills/insight-plan/SKILL.md) ([plan-template.md](./skills/insight-plan/resources/plan-template.md), [capsule-structure.md](./skills/insight-plan/resources/capsule-structure.md), [concepts-brief-template.md](./skills/insight-plan/resources/concepts-brief-template.md))
  - `/insight-review`: [SKILL.md](./skills/insight-review/SKILL.md) ([orchestration-flow.md](./skills/insight-review/resources/orchestration-flow.md), [review-report-template.md](./skills/insight-review/resources/report-templates/review-report-template.md))
- **Orchestrators & Synthesizers**: [`insight-orchestrator`](./agents/insight-orchestrator.md), [`insight-bootstrap-orchestrator`](./agents/insight-bootstrap-orchestrator.md), [`insight-plan-synthesizer`](./agents/insight-plan-synthesizer.md), [`insight-report-synthesizer`](./agents/insight-report-synthesizer.md)
- **Governance Rules**: [AGENTS.md](./rules/AGENTS.md)

## Invariants

- `[INSIGHT-INV-01]` **Local-First Partitioning**: All governance artifacts are strictly confined to project-local `.insight/`.
- `[INSIGHT-INV-02]` **Immutable Markdown Contract**: `plan.md` acts as the authoritative contract and contains zero YAML frontmatter.
- `[INSIGHT-INV-03]` **Zero Sidecar Bloat**: Feature contracts reside exclusively in `plan.md` without sidecar JSONs (`manifest.json`, `pre-validation.json`) or separate `spec.md`.
- `[INSIGHT-INV-04]` **Single Diff Report & Agent Reusability**: Review audits stream findings in memory and produce strictly ONE consolidated `review.md` ending with an Executable Agent Prompt Block.
- `[INSIGHT-INV-05]` **Credential Isolation**: Never commit API keys, tokens, or credentials to capsule or configuration files.

## Verification

From the repository root, run:

```bash
python ../scripts/validate_plugin.py
```
(Or `python scripts/validate_plugin.py` from repository root.)
