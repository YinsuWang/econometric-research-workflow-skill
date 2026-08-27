---
name: econometric-research-workflow
description: "Use for auditable observational or panel econometric workflows that combine project audit, research contracts, DID/IV/mechanism specification search, staged data governance, diagnostics, human gates, and reproducible reporting."
---

# Econometric Research Workflow

Use this skill when a user asks to set up, audit, extend, or run an auditable econometric research workflow, especially for panel, DID, staggered-DID, IV, mechanism, robustness, or specification-curve work. The skill is an orchestration and governance layer; the project adapter supplies the study-specific variables, data paths, estimands, estimators, and gates.

## Operating modes

Select the smallest mode that satisfies the request:

1. `audit`: inventory the existing project, code, data, contracts, results, dependencies, and overwrite risks without running formal regressions.
2. `contract`: freeze or review the research question, estimand, sample, treatment, outcome, candidate roles, estimator, data policy, and stage gates.
3. `stage`: discover, download, clean, and validate candidate data in staging; do not merge into an authoritative panel without the project gate.
4. `explore`: generate and run a finite, registered specification grid, preserving every completed, failed, unsupported, and non-significant specification.
5. `review`: audit identification, weak-IV risk, support, overlap, pre-trends, mechanisms, multiple testing, and selection risk.
6. `report`: produce a complete, provenance-linked exploratory or confirmatory report and reproducibility bundle.

Read only the references needed by the selected mode:

- [protocol schema](references/protocol-schema.md) for adapters and research contracts;
- [identification gates](references/identification-gates.md) for DID, IV, mechanisms, controls, and reporting;
- [specification search](references/specification-search.md) for finite search spaces, multiple testing, and stopping;
- [results schema](references/results-schema.md) for registry and result records;
- [project adapter](references/project-adapter.md) when connecting this skill to a new project.

## Non-negotiable invariants

- Read the project-local `AGENTS.md` and authoritative project state before changing or estimating anything.
- Treat the project adapter as a routing map, not as a replacement for authoritative contracts, frozen data, or stage-gate decisions.
- Preserve raw data. Store transformed data and provenance separately. Use dated/versioned derived outputs.
- Treat master panels, frozen samples, index weights, treatment status, and approved measurement definitions as immutable unless an explicit project decision reopens them.
- Register every specification before execution. Preserve successes, failures, non-significant results, unsupported cells, missing-support errors, and contradictory signs.
- Never select controls, IVs, mechanisms, samples, transformations, lags, event windows, or estimators because their p-values look better.
- Keep estimands and variable roles separate: an IV, a mechanism, an outcome component, a post-treatment variable, and a control are not interchangeable.
- Pre-trend and placebo tests usually seek failure to reject the null; that is not proof of parallel trends. Robustness is assessed by direction, magnitude, interval, support, and assumptions, not by requiring every p-value to be below 0.05.
- Statistical IV relevance does not establish the exclusion restriction. Formal IV promotion requires the project’s human-review gate.
- Do not report causal results while the authoritative stage gates are closed. An exploratory flag is not a formal result.
- Codex may propose and organize candidates, but it must not silently promote a candidate, change the estimand, or update a gate.

## Standard workflow

1. **Audit first.** Map existing files, data lineage, code dependencies, current results, and possible overwrites. Do not rebuild a functioning project merely to fit this skill.
2. **Separate generic rules from project parameters.** Keep invariants here; put study-specific settings in the adapter and authoritative contracts.
3. **Freeze the contract.** Record the outcome, treatment, unit, time, estimand, sample rule, estimator, comparison group, candidate pools, and approval boundaries.
4. **Stage data safely.** Preserve sources and hashes, document coverage and missing-value rules, and keep new data out of the master panel until approved.
5. **Register candidates.** Controls require a theoretical confounding path; mechanisms require an external, temporally ordered outcome chain; IV candidates require a relevance and exclusion-risk record before statistical screening.
6. **Generate a finite specification grid.** Use modular blocks and explicit compatibility rules. Set a computational budget. Do not expand the grid in response to insignificant results.
7. **Execute deterministically.** Use a stable specification ID, fixed seeds where relevant, deterministic Stata/Python templates, isolated run directories, and a result record for every specification.
8. **Diagnose by family.** Apply the relevant support, pre-trend, weak-identification, direct-channel, spillover, missingness, multiple-testing, and robustness checks. Read [identification gates](references/identification-gates.md).
9. **Review and promote manually.** Only explicitly approved candidates may enter a formal estimand or IV analysis. Keep exploratory and confirmatory outputs separate.
10. **Report and reproduce.** Include the search denominator, all exclusions and failures, exact specifications, data hashes, software versions, estimator details, and unresolved limitations.

## Search and stopping rule

The valid stopping condition is exhaustion of the versioned candidate space, completion of the registered computational budget, or a design/data gate that requires a stop. Finding a nominally significant bundle is never a stopping condition. If a user requests “try until significant,” convert that request into `explore` mode, register the finite search space, and label any full-chain flag as exploratory only.

## Current-project routing

When this package is used inside this repository, first read the project adapter at `research_config/econometric_research_workflow_bri_ep_20260827_v01.json`, then follow the authoritative paths it points to. The adapter must not duplicate or override current stage-gate values. The BRI-EP-specific treatment dates, indicator sources, sample decisions, IV status, and reporting rules remain project-local.

## Execution boundary

This skill can orchestrate local Python and Stata work when the user authorizes execution. It does not grant permission to download restricted data, alter frozen assets, publish results, push external changes, or bypass a human gate. If a required contract, data source, estimator, or approval is missing, record the blocker and stop that branch.
