# Insight Feature Capsule Directory Layout

Every feature managed by Insight lives in its own dedicated capsule under `.insight/features/<feature-id>/`:

```text
.insight/features/<feature-id>/
├── spec.md                   # Ingested and normalized requirements
├── plan.md                   # Grounded, machine-validated implementation plan contract
├── pre-validation.json       # Multi-lens pre-flight verdicts and blocker status
├── manifest.json             # Cryptographic SHA-256 hashes, approval sign-off, and audit trail
├── plan.patch.md             # (Optional) Living micro-patch proposing legitimate plan adjustments
└── reviews/                  # (Optional) Design review reports generated via /insight-review
    ├── zoom_out_report.md
    ├── comprehension_report.md
    ├── critic_report.md
    ├── intermediate_zoom_out_report.md
    ├── implementation_readiness_report.md
    └── consolidated_review_report.md
```

## Schema References

- `manifest.json`:
```json
{
  "feature_id": "<feature-id>",
  "spec_hash": "<sha256-of-spec.md>",
  "plan_hash": "<sha256-of-plan.md-body-excluding-frontmatter>",
  "status": "approved",
  "approved_by": "<author-handle>",
  "approved_at": "<iso8601-timestamp>",
  "commit_sha": "<git-sha-at-approval>"
}
```
