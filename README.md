<div align="center">
  <img src="./insight/assets/logo.svg" alt="Insight Logo" width="112" height="112" />
  <h1>Insight — Autonomous Code Governance &amp; Specification Lifecycle</h1>
  <p>
    <strong>Contract-first planning, zero-pollution architecture dossiers, and in-memory multi-lens diff auditing for AI coding assistants.</strong>
  </p>
  <p>
    <a href="./insight/plugin.json"><img src="https://img.shields.io/badge/version-0.4.0-0284C7?style=flat-square" alt="Version 0.4.0" /></a>
    <a href="./LICENSE"><img src="https://img.shields.io/badge/license-Apache--2.0-38BDF8?style=flat-square" alt="License Apache-2.0" /></a>
    <a href="./insight/README.md"><img src="https://img.shields.io/badge/platform-Google%20Antigravity-0F172A?style=flat-square" alt="Google Antigravity Plugin" /></a>
    <a href="#portable-usage-other-ai-assistants"><img src="https://img.shields.io/badge/portable-AGENTS.md%20%2B%20SKILL.md-1E293B?style=flat-square" alt="Portable AGENTS.md and SKILL.md" /></a>
    <a href="#14-agent-architecture"><img src="https://img.shields.io/badge/agents-14%20specialized%20personas-0369A1?style=flat-square" alt="14 Specialized Agents" /></a>
  </p>
  <p>
    <a href="#why-insight">Why Insight</a> •
    <a href="#end-to-end-lifecycle">Lifecycle</a> •
    <a href="#core-workflows">Core Workflows</a> •
    <a href="#14-agent-architecture">Agent Roster</a> •
    <a href="#installation">Installation</a> •
    <a href="#quick-start">Quick Start</a>
  </p>
</div>

---

## Why Insight?

AI coding assistants write code fast, but without explicit architectural grounding they routinely introduce **specification drift**, **boundary violations**, **scope creep**, and **unverified diffs**.

**Insight** solves this by enforcing a disciplined, local-first governance lifecycle inside `.insight/`:

| Pain Point | How Insight Solves It |
| :--- | :--- |
| **Source directory clutter** | `/insight-bootstrap` generates a 1:1 mirrored architecture dossier tree under `.insight/bootstrap/` without touching a single source file. |
| **Spec ambiguity & YAGNI bloat** | `/insight-plan` runs interactive scope probing (`ask_question`), checks alignment confidence ($S < 90$), and audits drafts across **6 pre-validation lenses** in memory. |
| **Fragmented planning artifacts** | Every feature lives in one pure-Markdown contract (`.insight/features/<id>/plan.md`) with zero YAML frontmatter and zero sidecar JSONs. |
| **Context-heavy, noisy reviews** | `/insight-review` evaluates git diffs + untracked files across **4 parallel in-memory lenses**, refutes false-positive blockers via AST evidence, and emits a single `.insight/features/<id>/review.md`. |
| **Manual handoff friction** | Both `plan.md` and `review.md` conclude with a copy-pasteable **Executable Agent Prompt Block** for 1-click implementation or remediation. |

---

## End-to-End Lifecycle

```mermaid
flowchart LR
    B["/insight-bootstrap<br/>1:1 Mirrored Architecture Dossiers"] --> P["/insight-plan<br/>Spec + 6-Lens Pre-Validation"]
    P --> C["Approved plan.md<br/>(Executable Agent Prompt)"]
    C --> I["Code Implementation<br/>(Human or AI Agent)"]
    I --> R["/insight-review<br/>4 Parallel In-Memory Auditors"]
    R --> G["Consensus Blocker Gate<br/>(AST Refutation Check)"]
    G --> Out["Single review.md<br/>(Remediation Prompt + Patch)"]
    Out -.->|"Fix Blockers / Majors"| I
```

---

## Core Workflows

### 1. `/insight-bootstrap` — Solution Architecture Mirroring
Analyzes a target repository or subtree in post-order (deepest modules first) and builds a complete architectural baseline strictly inside `.insight/bootstrap/`.

- **Interactive Scope Gate**: Prompts which top-level solution parts to document (or defaults to `.`), with a mandatory confirmation gate when >15 subdirectories are discovered.
- **Parallel Subagent Fan-Out**: Automatically delegates balanced subtrees to `insight-bootstrap-orchestrator` workers when >5 pruned code directories exist.
- **Generated Artifacts**:
  - `.insight/bootstrap/README.md` — Master system overview, topology Mermaid diagram, global invariants, and verification commands.
  - `.insight/bootstrap/<rel_path>/README.md` — Per-component dossiers with file breakdowns, exported symbols, `[ARCH-xx]` invariants, side effects, and data-flow diagrams.
  - `.insight/bootstrap/repository-map.json` — Machine-readable symbol and component inventory used to ground `/insight-plan` and `/insight-review`.
- **Runbook**: [insight/skills/insight-bootstrap/SKILL.md](./insight/skills/insight-bootstrap/SKILL.md)

### 2. `/insight-plan` — Grounded Plan Synthesis
Transforms specifications, Jira tickets, or product docs into a single authoritative implementation contract at `.insight/features/<feature-id>/plan.md`.

- **Auto-Provisioning**: Automatically runs `/insight-bootstrap` first if `.insight/bootstrap/repository-map.json` is missing.
- **Confidence-Gated Probing**: Normalizes requirements into `[REQ-xx]` tokens and triggers sequential `ask_question` alignment checks whenever alignment confidence drops below $S = 90$.
- **6-Lens In-Memory Pre-Validation**: Evaluates draft plans across Zoom-Out, Comprehension, Design Critique, Implementation Readiness, Structural Layout, and Technical Style before sealing.
- **Single Authoritative Contract**: Emits strictly one pure-Markdown `plan.md` (status: `Draft` | `Pending Approval` | `Approved` | `Superseded`) ending with an **Executable Agent Prompt Block**.
- **Runbook**: [insight/skills/insight-plan/SKILL.md](./insight/skills/insight-plan/SKILL.md)

### 3. `/insight-review` — Parallel Diff-to-Plan Audit
Compares working tree changes (`git diff HEAD` + untracked files via `git status --porcelain`) or branch diffs (`git diff origin/main...HEAD`) against an approved `plan.md`.

- **4 Parallel In-Memory Lenses**: Evaluates Spec Compliance, Architecture Boundaries, Security & Secrets, and Clean Code without writing intermediate markdown files.
- **Consensus Blocker Challenge**: Subjects every `🔴 Blocker` to adversarial AST verification to eliminate false positives before reporting.
- **Single Actionable Report**: Writes `.insight/features/<feature-id>/review.md` with verdict (`PASSED`, `WARNING`, `BLOCKED`), `[REQ-xx]` coverage matrix, scope-drift analysis, optional `plan.patch.md` diff, and a 1-click remediation **Executable Agent Prompt Block**.
- **Runbook**: [insight/skills/insight-review/SKILL.md](./insight/skills/insight-review/SKILL.md)

---

## 14-Agent Architecture

Insight coordinates **14 specialized agent personas** defined under [insight/agents/](./insight/agents/):

### Orchestrators & Synthesizers
| Agent | Role | Responsibility |
| :--- | :--- | :--- |
| [`insight-orchestrator`](./insight/agents/insight-orchestrator.md) | Master Orchestrator | Coordinates plan synthesis, 4-lens diff audits, consensus challenge, and single-report emission. |
| [`insight-bootstrap-orchestrator`](./insight/agents/insight-bootstrap-orchestrator.md) | Bootstrap Worker | Inspects assigned source partitions and writes mirrored dossiers under `.insight/bootstrap/`. |
| [`insight-plan-synthesizer`](./insight/agents/insight-plan-synthesizer.md) | Plan Synthesizer | Compiles `[REQ-xx]`, `[ARCH-xx]`, scope guard, pre-validation verdicts, and prompt blocks into `plan.md`. |
| [`insight-report-synthesizer`](./insight/agents/insight-report-synthesizer.md) | Report Synthesizer | Consolidates in-memory audit findings into `review.md` with verdict and remediation prompt block. |

### Plan Pre-Validation Lenses (`/insight-plan`)
| Agent | Standard | Focus |
| :--- | :--- | :--- |
| [`insight-zoom-out-reviewer`](./insight/agents/insight-zoom-out-reviewer.md) | [zoom-out-standard.md](./insight/skills/insight-review/resources/review-standards/zoom-out-standard.md) | YAGNI bloat, root-problem alignment, ecosystem reuse, and TRIZ contradictions. |
| [`insight-comprehension-reviewer`](./insight/agents/insight-comprehension-reviewer.md) | [comprehension-standard.md](./insight/skills/insight-review/resources/review-standards/comprehension-standard.md) | Naive-reader self-containment, undefined jargon, and vague assertions. |
| [`insight-design-critic`](./insight/agents/insight-design-critic.md) | [feature-spec-standard.md](./insight/skills/insight-review/resources/review-standards/feature-spec-standard.md) | Interface segregation, state machine completeness, security, and resource budgets. |
| [`insight-readiness-reviewer`](./insight/agents/insight-readiness-reviewer.md) | [implementation-readiness-standard.md](./insight/skills/insight-review/resources/review-standards/implementation-readiness-standard.md) | Exhaustive target file paths, topological phasing, and deterministic verification commands. |
| [`insight-structural-reviewer`](./insight/agents/insight-structural-reviewer.md) | [plan-template.md](./insight/skills/insight-plan/resources/plan-template.md) | Pure-Markdown layout (zero YAML frontmatter), heading hierarchy, schemas, and Mermaid syntax. |
| [`insight-style-reviewer`](./insight/agents/insight-style-reviewer.md) | — | Technical precision, consistent naming/enums, acronym discipline, and fluff removal. |

### Diff Audit Lenses (`/insight-review`)
| Agent | Standard | Focus |
| :--- | :--- | :--- |
| [`insight-spec-auditor`](./insight/agents/insight-spec-auditor.md) | [diff-audit-standard.md](./insight/skills/insight-review/resources/review-standards/diff-audit-standard.md) | Verifies `[REQ-xx]` implementation coverage and flags unplanned scope creep. |
| [`insight-architecture-auditor`](./insight/agents/insight-architecture-auditor.md) | [diff-audit-standard.md](./insight/skills/insight-review/resources/review-standards/diff-audit-standard.md) | Enforces `[ARCH-xx]` invariants and module boundaries from `.insight/bootstrap/`. |
| [`insight-security-auditor`](./insight/agents/insight-security-auditor.md) | [diff-audit-standard.md](./insight/skills/insight-review/resources/review-standards/diff-audit-standard.md) | Scans diffs for hardcoded secrets, injection sinks, and unsafe deserialization. |
| [`insight-clean-code-auditor`](./insight/agents/insight-clean-code-auditor.md) | [diff-audit-standard.md](./insight/skills/insight-review/resources/review-standards/diff-audit-standard.md) | Audits idiomatic style, naming, and adherence to repo or `.insight/standards/` conventions. |

---

## `.insight/` Workspace Anatomy

When Insight runs inside a target repository, all governance state stays strictly inside `.insight/`:

```text
.insight/
├── bootstrap/
│   ├── README.md                     # Master repository architecture blueprint
│   ├── repository-map.json           # Indexed component & public symbol catalog
│   └── <relative_path>/
│       └── README.md                 # 1:1 mirrored component architecture dossier
├── architecture/                     # (Optional) Custom boundary baselines (boundaries.json)
├── standards/                        # (Optional) Custom coding rules (coding-conventions.md)
└── features/
    └── <feature-id>/                 # Lowercase kebab-case: ^[a-z0-9]+(-[a-z0-9]+)*$
        ├── plan.md                   # Authoritative pure-Markdown contract & agent prompt
        ├── review.md                 # Single consolidated diff audit & remediation prompt
        └── plan.patch.md             # (Optional) Living micro-patch for legitimate drift
```

### Severity Classification
- 🔴 **Blocker**: Missing `[REQ-xx]` implementation, `[ARCH-xx]` invariant breach, security/secret leak, or broken prerequisite.
- 🟡 **Major**: Scope creep outside `## 4. In-Scope Modules`, incomplete error paths, or standards drift requiring remediation before merge.
- 🟢 **Nit**: Minor naming, formatting, or readability suggestions.

---

## Installation

### Google Antigravity (Recommended)

**Option A — Global Plugin Install (Available Across All Workspaces):**

```bash
# macOS / Linux
git clone https://github.com/salarvand/Assistance.git /tmp/assistance && \
mkdir -p ~/.gemini/config/plugins && \
cp -r /tmp/assistance/insight ~/.gemini/config/plugins/insight
```

```powershell
# Windows (PowerShell)
git clone https://github.com/salarvand/Assistance.git "$env:TEMP\assistance"
New-Item -ItemType Directory -Force "$HOME\.gemini\config\plugins" | Out-Null
Copy-Item -Recurse -Force "$env:TEMP\assistance\insight" "$HOME\.gemini\config\plugins\insight"
```

**Option B — Workspace-Scoped Install:**
Copy `insight/` into `<your-project>/.agents/plugins/insight/` and reload customizations in Antigravity.

### Portable Usage (Other AI Assistants)

Because Insight's rules and workflows are plain Markdown (`AGENTS.md` and `SKILL.md`), you can adapt them for other AI coding tools:

| Assistant | How to Use Insight |
| :--- | :--- |
| **Claude Code** | Copy [insight/rules/AGENTS.md](./insight/rules/AGENTS.md) rules into `CLAUDE.md` and invoke the `SKILL.md` runbooks as slash commands under `.claude/commands/`. |
| **Cursor** | Reference [insight/rules/AGENTS.md](./insight/rules/AGENTS.md) in `.cursor/rules/` and attach individual `SKILL.md` files with `@` when planning or reviewing. |
| **Gemini CLI / Codex** | Load [insight/rules/AGENTS.md](./insight/rules/AGENTS.md) as workspace `AGENTS.md` instructions and point the agent to [insight/skills/](./insight/skills/) runbooks. |

---

## Quick Start

1. **Map Your Codebase Architecture** (zero changes to source files):
   ```text
   /insight-bootstrap
   ```
2. **Synthesize a Grounded Feature Plan** from a spec, Jira ticket, or description:
   ```text
   /insight-plan --feature-id order-book-matching
   ```
   Review `.insight/features/order-book-matching/plan.md`, approve it, and run the **Executable Agent Prompt Block** at the bottom of the file.
3. **Audit Your Code Diff Before Merge**:
   ```text
   /insight-review order-book-matching
   ```
   Inspect `.insight/features/order-book-matching/review.md` and copy its remediation prompt block if any `🔴 Blocker` or `🟡 Major` tasks remain.

---

## Repository Structure & Verification

```text
Assistance/
├── README.md                         # Project overview & GitHub documentation
├── LICENSE                           # Apache License 2.0
├── .gitignore                        # Ignores local .agents/plugins/ & .insight/ runs
├── scripts/
│   └── validate_plugin.py            # Zero-dependency manifest, link, & schema validator
└── insight/                          # Canonical Antigravity plugin bundle
    ├── plugin.json                   # Plugin manifest (v0.4.0)
    ├── README.md                     # Plugin-level reference guide
    ├── assets/logo.svg               # Plugin icon
    ├── rules/AGENTS.md               # Core governance invariants
    ├── agents/                       # 14 specialized subagent definitions
    └── skills/                       # /insight-bootstrap, /insight-plan, /insight-review
```

Run the repository consistency validator (Python 3.10+, zero external dependencies):

```bash
python scripts/validate_plugin.py
```

---

## Governance Invariants

Defined formally in [insight/rules/AGENTS.md](./insight/rules/AGENTS.md):

1. **Local-First Partitioning**: Governance state stays strictly under `.insight/`; feature IDs enforce `^[a-z0-9]+(-[a-z0-9]+)*$`.
2. **Authoritative Markdown Contract**: `plan.md` is pure Markdown (zero YAML frontmatter, zero sidecar JSONs).
3. **Multi-Lens Severity Standards**: Uniform `🔴 Blocker`, `🟡 Major`, and `🟢 Nit` grading across pre-validation and diff audits.
4. **Single Review Report**: `/insight-review` streams all 4 auditors in memory and writes strictly one `review.md`.
5. **Credential Isolation**: Never store API keys, tokens, or credentials in `.insight/` files; use `INSIGHT_*` environment variables or `~/.insight/credentials`.

---

## License

Licensed under the [Apache License 2.0](./LICENSE).
