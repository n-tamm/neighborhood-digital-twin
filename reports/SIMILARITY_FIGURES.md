# Similarity Communication Figures

## Reeds Lake walkthrough

The report and walkthrough use the Reeds Lake area in Kent County, Michigan, Census tract 123
(`26081012300`). Its ten three-year matches span six states. Job 800 now defaults to this tract
and names the case output `05_neighborhood_case_study.png`. The
[report figure guide](FINAL_REPORT_FIGURES.md#rebuild-the-reeds-lake-analogue-figure) has the
verified Reeds Lake figure recipe and source extract.

## Reviewed November 29 build

- **Build ID:** `20261129T153738278635Z`
- **Databricks job:** `800 Presentation | Similarity Communication Figures`
- **Job run:** `1119453252796932` (successful in 63 seconds)
- **Managed volume:**
  `/Volumes/workspace/neighborhood_twin_evaluation/similarity_evaluation_figures/build_id=20261129T153738278635Z/`
- **Manifest:**
  `workspace.neighborhood_twin_evaluation.similarity_evaluation_figure_manifest`
- **Case study:** Oakland County, Michigan, tract `26125144200`, three-year horizon

The five PNGs are a matched evidence set. The manifest records the exact audit, selection,
forecast validation, retrieval, and serving runs used by the build. The app uses the first four
figures. The final report uses the coverage figure and the
[Reeds Lake case](FINAL_REPORT_FIGURES.md#rebuild-the-reeds-lake-analogue-figure).

## Figure inventory and interpretation

1. **`01_similarity_workflow.png`** explains the sequence from the current tract state through
   training-only preprocessing, time-safe candidates, exact retrieval, observed later outcomes,
   and application evidence. It is the clearest opening figure for explaining the method.
2. **`02_similarity_stability_and_selection.png`** shows that small family-weight changes retain
   most of the original top ten, while removing a whole feature family or changing PCA dimensions
   is a materially different model. Weighted matching also has lower validation error than PCA at
   both supported horizons, which supports its use as the application default.
3. **`03_analogue_outcome_utility.png`** compares both supervised models, both analogue
   summaries, and two baselines on the same historical validation queries. State trend had
   the lowest error at both horizons. Boosted trees beat both analogue estimates at both
   horizons. The three-year distance-weighted analogue estimate beat regularized linear
   regression. Use the forecast report's later-period figures for that separate evaluation.
4. **`04_current_analogue_coverage.png`** shows that 46,719 of 85,528 canonical current tracts
   (54.6%) support the complete selected method at each horizon. Unsupported results keep an
   explicit reason and must not be silently replaced with another representation.
5. **`05_oakland_county_case_study.png`** connects one current tract to ten matches across nine states,
   identifies the top match's feature-family gaps, and plots the ten observed later FHFA paths.
   The paths are historical observations, not forecasts or causal counterfactuals.

## Why the earlier Oakland case was selected

The Oakland County example met a predeclared communication rule: ten complete distinct-community
matches across nine states, complete three-year paths, and no query-side imputation. It was
not selected because its later outcomes looked favorable. One example cannot establish national
performance; figures 2 through 4 provide the broader evaluation and coverage evidence.

## Visual review

The November 29 build includes boosted trees and draws the Oakland state count directly from the
serving rows. It passed its five-file identity, lineage, and minimum-size checks. The four
similarity PNGs in the app match the corresponding build files by checksum.

## Standup walkthrough

Open
[`01_similarity_model_walkthrough.py`](../notebooks/08_final_analysis/01_similarity_model_walkthrough.py)
in Databricks. It reads the current manifest and published evidence, displays the figures in
method order, and includes short speaking callouts. When the published case image is for another
tract or horizon, it shows the selected case's observed trajectory rows.

The recommended sequence is: research question and boundary, five-table serving contract,
feature representation and preprocessing, the weighted-distance algorithm, time-safety, the
evaluation framework, representation selection, outcome utility, current coverage, exact batch
scale, Reeds Lake example, and interpretation limits.

## Reproduce or refresh

After deploying the reviewed branch, confirm that jobs 601, 602, 604, and 700 represent the
approved evidence. Job 800 also requires job 602 to use the validation run recorded in the
finalized forecast specifications.

```powershell
databricks bundle run similarity_communication_figures --profile neighborhood-twin -t team
databricks bundle run table_metadata_pipeline --profile neighborhood-twin -t team
```

A style-only change requires job 800 and then job 900. A model, evaluation, or serving change must
refresh the relevant upstream job first. Do not edit or replace PNG files manually.

## Report-use boundary

These figures support claims about method design, validation behavior, current coverage, and one
transparent example. They do not show locked-test performance, prove causal similarity, create a
calibrated uncertainty interval, or establish that every tract has usable historical analogues.
