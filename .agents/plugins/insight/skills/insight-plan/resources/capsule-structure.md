# Insight Feature Capsule Directory Layout

Every feature managed by Insight lives in its own dedicated capsule under `.insight/features/<feature-id>/`:

```text
.insight/features/<feature-id>/
├── plan.md                   # Single comprehensive implementation plan contract & executable prompt
├── review.md                 # Single comprehensive diff-to-plan audit report & remediation prompt
└── plan.patch.md             # (Optional) Living micro-patch proposing legitimate plan adjustments
```

## Structure Overview

1. **`plan.md`**:
   - The authoritative source of truth for the feature lifecycle.
   - Pure Markdown formatting (zero YAML frontmatter).
   - Integrates normalized requirements, bootstrap codebase grounding, concrete targets, architectural invariants, pre-validation audit verdicts, sign-off status, and an Executable Agent Prompt Block.
   - Eliminates legacy sidecar files (`manifest.json`, `pre-validation.json`, `spec.md`).

2. **`review.md`**:
   - Generated during `/insight-review` after code diffs are evaluated in-memory.
   - Consolidates all 4 lens findings into strictly one comprehensive report.
   - Concludes with an Executable Agent Prompt Block directing downstream remediation agents to resolve blockers or complete pending tasks.
