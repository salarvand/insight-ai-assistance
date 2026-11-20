# Insight: Autonomous Code Governance & Specification Lifecycle

Insight is an environment-agnostic code governance and design review platform built on the Elephant-Goldfish Model (EGM) philosophy.

## Capabilities

- **/insight-plan**: Grounded plan synthesis from specifications, Jira tickets, or doc folders, incorporating codebase comprehension, confidence-gated alignment probing, multi-lens pre-validation, and cryptographic manifest sign-off.
- **/insight-review**: Full 5-phase EGM review pipeline executing cold-eyed, multi-lens audits (Initial Zoom Out, Comprehension, Design Critique, Intermediate Zoom Out, and Implementation Readiness) and producing actionable consolidated remediation reports.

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
    └── reviews/                      # Multi-phase EGM review reports
```

## Review Phases (EGM Philosophy)

1. **Stage 1: Initial Zoom Out** — Macro simplicity, YAGNI, architecture fit, and TRIZ contradiction resolution.
2. **Stage 2: Comprehension Test** — Cold-eyed readability audit by naive reader persona; flags undefined terms and unstated assumptions.
3. **Stage 3: Design Critique** — Adversarial deep-dive into architectural integrity, boundary isolation, data modeling, and security.
4. **Stage 4: Intermediate Zoom Out** — Mid-flight recalibration to prune over-engineering and prevent remediation bloat.
5. **Stage 5: Implementation Readiness** — Pragmatic verification of actionable file targets, interface definitions, build configs, and test strategies.
6. **Consolidation** — Deduplicated finding synthesis categorized into 🔴 Blocker, 🟡 Major, and 🟢 Nit with complete cross-stage traceability.
