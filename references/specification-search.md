# Finite specification search

## Discovery and confirmation

Use two clearly labelled modes:

- **Discovery:** generate all combinations allowed by the registered candidate pool, estimate them, rank them for review, and retain every result. Discovery may identify promising bundles but does not produce a confirmatory p-value.
- **Confirmation:** freeze a small candidate set before inspecting confirmation outcomes. Use an untouched sample, cohort, or other pre-declared validation design when feasible. Report the validation result separately from any pooled efficiency estimate.

## Modular search space

Represent candidates as blocks rather than arbitrary feature engineering:

```text
base design
  × estimator family
  × pre-registered control sets
  × pre-registered outcome/index variants
  × pre-registered treatment/sample variants
  × mechanism family and proxy
  × IV candidate and endogenous variable
```

Each combination needs compatibility rules. For example, an external mechanism may not be used as a total-effect control, a time-invariant variable may be absorbed by unit fixed effects, and a candidate IV may apply to a continuous dose but not to an adoption ATT.

## Stable execution

Every specification should have:

- a canonical JSON definition;
- a stable hash-based `spec_id`;
- the contract and data hashes used;
- estimator, fixed effects, clustering, event window and seed;
- sample and support diagnostics;
- a status of `completed`, `failed`, `unsupported`, `blocked`, or `skipped`;
- an explicit reason for every non-completed status.

Use deterministic templates for Stata and Python. The model may explain or prioritize work, but calculations, IDs, parsing and gate updates should be handled by deterministic code.

## Stopping

Stop after the registered grid, budget, or saturation rule is exhausted, or when a design gate blocks the branch. Do not keep changing formulas until a p-value crosses a threshold. A discovery report should include the tested denominator, pass rates, correction method, candidate coverage, failure reasons and the complete result registry.

## Practical ranking

Rank candidates using a vector of evidence fields rather than one opaque score:

```text
theory_fit
data_quality
support_overlap
pretrend_diagnostic
weak_identification
direct_channel_risk
effect_precision
direction_stability
multiple_testing_status
```

If a convenience score is used for triage, label it as a search-priority score, never as a probability of causal truth.
