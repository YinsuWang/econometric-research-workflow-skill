# Result registry schema

Store one JSON object per specification in a JSONL registry or an equivalent database table. Keep the specification definition and the estimation result together through a stable `spec_id`.

Required fields:

```json
{
  "spec_id": "sha256-prefix",
  "run_id": "run-20260827-001",
  "status": "completed",
  "contract_hash": "sha256-or-null",
  "data_hash": "sha256-or-null",
  "estimand": "named-estimand",
  "estimator": "named-estimator",
  "sample": {"name": "baseline", "n": 0, "units": 0, "clusters": 0},
  "specification": {
    "outcome": "outcome",
    "treatment": "treatment",
    "controls": [],
    "iv": null,
    "mechanism": null,
    "fixed_effects": ["unit", "time"],
    "cluster": "unit"
  },
  "diagnostics": {
    "pretrend": {"status": "not_run"},
    "support": {"status": "not_run"},
    "weak_iv": {"status": "not_applicable"},
    "multiple_testing_family": "family-id"
  },
  "provenance": {"command": "", "software": "", "started_at": "", "ended_at": ""}
}
```

Additional rules:

- `status=failed`, `unsupported`, `blocked`, or `skipped` requires `failure_reason` or `blocker`.
- A completed result should include the effect estimate, standard error, confidence interval, p-value, and exact support counts when the estimator returns them.
- `formal_approved=true` requires a human approval reference and the applicable gate reference.
- A p-value or a nominal full-chain flag must never be the only promotion field.
- Keep a separate table for candidate-level decisions so a failed specification is not mistaken for a rejected research idea.
