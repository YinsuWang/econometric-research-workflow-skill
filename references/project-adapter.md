# Project adapter guidance

The adapter connects the generic Skill to an existing research repository. It should be small, readable, versioned, and safe to regenerate. It should not copy the full project memory or duplicate all stage-gate values.

## Adapter responsibilities

- identify the project topic and unit of observation;
- point to `AGENTS.md`, research contracts, treatment registry, sample manifest, measurement manifest, and current stage-gate authority;
- map outcome, treatment, unit, time, cohort and key variable roles;
- declare the primary and sensitivity estimands;
- declare source, staging, licensing, missingness, encoding and hash policies;
- list only approved or human-proposed candidate pools;
- declare which operations are exploratory and which require approval;
- provide the compatible estimator wrappers and output schema.

## Adapter safety

- Use relative paths from the project root where possible.
- Treat the project’s `AGENTS.md` and current contracts as higher authority than this adapter.
- Do not store passwords, keys, tokens or restricted source material in the adapter.
- Do not store a hand-copied result table as the current state. Point to its manifest or authority file.
- When two authority files disagree, stop and report the conflict instead of selecting by timestamp alone.

## Reuse in another project

Copy the generic Skill package and create a new adapter. Replace the study-specific fields, variable registry and contracts; keep the generic invariants unless the new project explicitly documents a narrower or stricter rule. Test the adapter with a read-only audit before enabling estimation.
