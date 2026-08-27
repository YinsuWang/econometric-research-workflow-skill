# Protocol and adapter schema

The skill has two layers:

- **Generic layer:** invariants, workflow modes, audit requirements, result schemas, and human-gate rules.
- **Project layer:** the research question, data paths, variable mappings, estimator contract, sample, treatment timing, source rules, and current gate authority.

The project layer should be a small JSON or YAML adapter. It is a routing document, not a second source of truth. Every mutable or authoritative field should point to the contract that owns it.

Minimum adapter fields:

```json
{
  "schema_version": "1.0",
  "adapter_id": "project-name-workflow-v01",
  "study": {
    "topic": "short description",
    "unit": "country",
    "time_variable": "year",
    "outcome": "outcome_variable",
    "treatment": "treatment_variable"
  },
  "authoritative_sources": {
    "project_instructions": "AGENTS.md",
    "research_contract": "path/to/research_contract.json",
    "sample_contract": "path/to/sample_contract.json",
    "stage_gates": "path/to/state_or_manifest.json"
  },
  "data_policy": {
    "raw_dir": "data/raw",
    "processed_dir": "data/processed",
    "metadata_dir": "data/metadata",
    "master_immutable": true,
    "raw_overwrite": false
  },
  "causal_design": {
    "primary_estimand": "state the estimand",
    "primary_estimator": "state the estimator",
    "comparison_group": "state the comparison group",
    "controls": {"selection": "theory_pre_treatment", "p_value_selection": false},
    "iv": {"candidate_source": "human_approved_only", "formal_approval_required": true},
    "mechanisms": {"external_outcomes_only": true}
  },
  "specification_space": {
    "control_sets": [[]],
    "iv_candidates": [],
    "mechanisms": ["none"],
    "estimators": ["primary"],
    "samples": ["baseline"]
  }
}
```

When an adapter conflicts with `AGENTS.md`, a current contract, or a frozen manifest, a review is required before execution. Do not resolve the conflict by silently choosing the most recent-looking file.

Do not copy project conclusions into this schema. Record paths, statuses, and decision references so the authoritative file can be read at run time.
