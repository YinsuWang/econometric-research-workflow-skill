# Identification and reporting gates

The workflow uses gates as review boundaries, not as a recipe for manufacturing significance.

| Gate | Minimum review | What it cannot establish automatically |
|---|---|---|
| Data and measurement | source, unit, coverage, missingness, transformations, hashes, reproducibility | construct validity from coverage alone |
| Estimand and treatment | treatment timing, absorbing/reversible status, comparison group, support, sample rule | that a different treatment definition is equivalent |
| Parallel trends | pre-treatment coefficients, joint tests, event support, placebo design, overlap | proof of parallel trends from a non-rejection |
| Controls | theoretical confounding path, pre-treatment timing, collinearity, support, local sample | that a control is valid because its coefficient is significant |
| IV relevance | first-stage coefficient, partial R², cluster-robust weak-IV diagnostics, underidentification, weak-IV-robust intervals | exclusion restriction, no direct effect, no spillover |
| IV promotion | IV Card, source quality, predeterminedness, direct-channel audit, leave-one-out/shock independence where relevant, human decision | validity from F statistics or a significant 2SLS estimate |
| Mechanism | external outcome, temporal order, treatment-to-mechanism path, mechanism-to-outcome evidence, coverage and missingness | natural indirect effect without a separate identification contract |
| Robustness | pre-registered alternative samples, treatment timing, estimator, outcome/index, outlier and shock rules; direction, magnitude, intervals and support | that every robustness estimate must be significant |
| Reporting | full specification denominator, multiple-testing method, failures, exact commands, hashes, software and gates | confirmation when the specification was selected after seeing all outcomes |

## Role boundaries

- An index component should not become a mediator of the same composite outcome merely because it is available.
- A post-treatment variable or mechanism variable should not be inserted as a main total-effect control.
- A country-level ever-treated status and an annual treatment indicator are different objects.
- A binary staggered-DID ATT, a continuous-dose effect, and an IV local effect must be named and reported separately.

## Multiple testing

Define hypothesis families before estimation. For confirmatory families use an appropriate family-wise error or selective-inference procedure; for discovery, FDR or ranking may be used only with an exploratory label. Always report the number of tested specifications and the correction family. A nominal full-chain flag may be stored as a descriptive field, but it cannot open a gate or replace the identification review.

## Human gates

At minimum, require explicit human approval for:

1. merging staged data into an authoritative panel;
2. changing a frozen sample, outcome, treatment or estimand;
3. promoting an IV to formal use;
4. interpreting an exploratory mechanism as a causal mediation claim;
5. opening a causal reporting gate.
