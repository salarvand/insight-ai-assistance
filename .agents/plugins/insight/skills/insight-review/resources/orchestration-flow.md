# Insight 5-Phase Review Orchestration Flow

Insight coordinates a 5-phase review pipeline executed by independent subagents with fresh context:

```mermaid
flowchart TD
    Doc["Target Design Document"] --> S1["Stage 1: Initial Zoom Out"]
    S1 --> S2["Stage 2: Comprehension Test"]
    S2 --> S3["Stage 3: Design Critique"]
    S3 --> S4["Stage 4: Intermediate Zoom Out"]
    S4 --> S5["Stage 5: Implementation Readiness"]
    S5 --> S6["Stage 6: Consolidated Synthesis"]

    subgraph S3_Parallel["Stage 3 Parallel Reviewers"]
        S3_1["insight-design-critic"]
        S3_2["insight-structural-reviewer"]
        S3_3["insight-style-reviewer"]
    end
    S3 --> S3_1 & S3_2 & S3_3

    subgraph S5_Parallel["Stage 5 Parallel Reviewers"]
        S5_1["insight-readiness-reviewer"]
        S5_2["insight-structural-reviewer"]
        S5_3["insight-style-reviewer"]
    end
    S5 --> S5_1 & S5_2 & S5_3
```

## Stage Rules

1. **Isolation**: Each stage must execute with strict focus on its assigned scope and standard.
2. **Context Passing**: Later stages receive the findings of earlier stages to prevent repeating identical findings and enable mid-flight recalibration (Stage 4).
3. **Traceability**: All consolidated tasks link back to specific stage findings.
