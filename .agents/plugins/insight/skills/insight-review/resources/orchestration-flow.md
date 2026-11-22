# Insight Diff-to-Plan Audit Orchestration Flow

Insight coordinates a 4-lens parallel audit streamed entirely in memory into a single comprehensive report:

```mermaid
flowchart TD
    Git["Git Working Tree / Branch Diff"] --> Extract["Diff Normalizer & AST Chunker"]
    Plan[".insight/features/<id>/plan.md"] --> Extract

    Extract --> Auditing["Parallel In-Memory Audit Lenses"]

    subgraph Auditing["4 Parallel In-Memory Lenses (Zero Disk I/O)"]
        L1["insight-spec-auditor<br/>([REQ-xx] & Scope Creep)"]
        L2["insight-architecture-auditor<br/>([ARCH-xx] & Boundaries)"]
        L3["insight-security-auditor<br/>(Secrets & Injection)"]
        L4["insight-clean-code-auditor<br/>(Conventions & Standards)"]
    end

    L1 & L2 & L3 & L4 --> Gate["Consensus Challenge Gate<br/>(Refute False-Positive Blockers)"]
    Gate --> Synth["insight-report-synthesizer"]
    Synth --> Report[".insight/features/<id>/review.md<br/>(Single Comprehensive Report & Agent Prompt)"]
```

## Guarantees
1. **Zero Intermediate Disk Bloat**: Evaluators stream results in memory; no stage markdown files are written.
2. **Deterministic Output**: Exactly one report is generated at `.insight/features/<id>/review.md`.
3. **Executable Remediation**: Report concludes with a copy-pasteable Executable Agent Prompt Block ready for downstream implementation agents.
4. **Living Micro-Patch Support**: Legitimate drift produces an inline patch proposal for one-command acceptance.
