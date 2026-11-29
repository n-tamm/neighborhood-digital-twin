# Expanded Historical Analogue Evaluation

## Why this stage exists

Jobs 502 and 601 established that the historical workflow is time-safe and that weighted
standardized matching is easier to explain and reasonably stable under small weight changes.
Those conclusions came from 16 queries per horizon, however. Job 602 expands the validation
sample before the application representation is frozen.

This is a model-selection workflow, not a final test. It reads only rows whose frozen temporal
role is `validation`; the locked temporal tests remain unavailable.

## Query selection

The eligible population contains validation tract-years with an observed FHFA target and an
out-of-time prediction from each comparator. The comparators are regularized linear regression,
gradient-boosted trees, state trend, and zero change. Queries are grouped by:

- forecast horizon;
- forecast-origin year;
- Census region; and
- development-state or held-out-state role.

Within each group, the same deterministic GEOID hash used by job 502 orders the tracts. Job 602
selects up to five queries from every available group, compared with one in job 502. This produces
a larger, geographically and temporally balanced sample without choosing examples based on their
later outcomes.

The first live coverage review showed that this balanced core could still miss a rare but relevant
category, including tracts below 25% single-family housing at one year. The workflow therefore
adds one deterministic query for any housing-composition, community-size, or ACS-uncertainty
category not already represented. The supplement is selected without looking at later outcomes
and adds only a few queries rather than multiplying every category into every sampling stratum.
The full sample is then compared with the eligible validation population so disproportionate
groups remain visible.

## Retrieval policy

Both representations search the same historical candidate population:

1. weighted standardized features with equal total weight per feature family; and
2. six-component PCA retained as the comparison representation.

A candidate outcome must end by the query year, the query tract cannot match itself, and
candidates remain limited to geographic-development states. Unlike the original baseline, job
602 keeps only the closest historical state from each physical candidate tract before choosing
the top ten. Every result therefore represents ten distinct communities rather than repeat years
from the same tract.

## Evaluation evidence

The workflow publishes the same retrieval and outcome metrics used by job 502, adds
gradient-boosted trees to the comparators, and adds scorecard slices for:

- housing-composition band;
- community-size band; and
- ACS-uncertainty band.

It also publishes selected-versus-eligible query shares. A share difference near zero means the
expanded sample resembles the eligible population for that category. A larger difference is a
warning that the aggregate result may be influenced by uneven sampling.

The final representation decision will not be made from MAE alone. Later-outcome accuracy from
job 602 must be interpreted together with the stability, feature-level fidelity, and explanation
evidence from job 601. Historical analogue estimates remain secondary context unless they show a
clear and repeatable advantage over the primary forecast.

## Publication checks

Job 602 stops before writing tables if:

- a query is not a validation row;
- a candidate outcome was unavailable at the query date;
- a query matches itself;
- a top-ten list repeats a physical candidate tract;
- weighted and PCA results do not cover identical queries;
- forecast comparators are incomplete, duplicated, or drawn from multiple validation runs;
- an available sampling group receives fewer than the requested number of queries; or
- an eligible housing-composition, community-size, or ACS-uncertainty category has no query; or
- coverage shares or run lineage do not reconcile.

## Databricks outputs

| Schema | Table | Role |
|---|---|---|
| `neighborhood_twin_model` | `historical_analogue_selection_match` | Expanded ranked match evidence |
| `neighborhood_twin_model` | `historical_analogue_selection_prediction` | Analogue estimates and forecast comparators |
| `neighborhood_twin_evaluation` | `historical_analogue_selection_summary` | Retrieval and representation diagnostics |
| `neighborhood_twin_evaluation` | `historical_analogue_selection_scorecard` | Overall and subgroup outcome evaluation |
| `neighborhood_twin_evaluation` | `historical_analogue_selection_coverage` | Selected-versus-eligible sample coverage |

## Current status

The November 29, 2026 job-602 refresh (Databricks run `688164878239239`) published 3,560 matches,
1,424 predictions, four retrieval summaries, 360 scorecard rows, and 77 coverage rows. The sample
contains 88 one-year and 90 three-year query tract-years. The selection MLflow run is
`dfb9b995774247948948882798e37e0c`. All four forecast comparators come from validation run
`f51ad8ff85c44fe5bbd665b20520f6e4`, whose GBT settings match the finalized specifications.

All hard checks passed: no nonvalidation queries, future candidate outcomes, self-matches,
incomplete top tens, duplicate physical candidates, or uncovered required categories were found.
All five tables have governed table descriptions and comments on every column.

Weighted retrieval produced the better overall analogue MAE at both horizons. Its median estimate
reached 0.0815 at one year versus PCA median at 0.0834. At three years, weighted median reached
0.0873 versus PCA median at 0.0958. The distance-weighted estimate was stronger for both
representations: 0.0794 versus 0.0810 at one year and 0.0840 versus 0.0903 at three years. Subgroup
results are mixed and rare categories have very small counts, so this is supporting evidence
rather than proof that weighted distance is universally more accurate.

Both supervised models and both baselines are compared on exactly the same query tracts and years
as the analogue estimates. State trend has the lowest MAE at both horizons, at 0.0689 and 0.0623.
Boosted trees (0.0719 and 0.0783) beat both weighted analogue summaries at both horizons.
At three years, the inverse-distance estimate (0.0840) beats regularized linear regression
(0.0950). These results support using analogues to explain what happened in earlier communities
alongside the supervised forecasts. This validation sample differs from the later-period forecast
evaluation.

Weighted standardized distance is now the selected application representation. This decision is
based on the combined evidence: local weight stability, feature-level interpretability, PCA's
sensitivity and hidden family gaps, and the expanded outcome comparison. PCA remains an internal
audit method. The application policy is also frozen at ten distinct physical candidate tracts.

This result led to the current-neighborhood retrieval and serving workflows now used by the
application. At the time of this selection, the separate forecast locked temporal tests were still
unopened; they were later evaluated under the frozen forecast finalization contract.
