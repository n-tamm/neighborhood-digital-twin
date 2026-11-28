# Notebooks

Tracked Databricks notebooks are exported as Python source so they can be reviewed in Git.
Run them through the job keys in the [Databricks runbook](../docs/PIPELINE_RUN_ORDER.md).
The runbook documents prerequisites, dependencies, and the tables each stage produces.
Reusable data and modeling logic lives in the [Python package](../src/neighborhood_twin/README.md).

| Folder | What runs here |
| --- | --- |
| [`01_feasibility/`](01_feasibility/) | Schema setup, public source ingestion, the ACS backfill, and Connecticut TIGER references. |
| [`02_data_quality/`](02_data_quality/) | Bronze source checks for integrity, grain, missing values, and coverage. |
| [`03_transformation/`](03_transformation/) | Clean sources, tract geography, gold profiles, historical targets, point-in-time features, model splits, and table metadata. |
| [`04_exploration/`](04_exploration/) | Readiness summaries, coverage checks, and 12 EDA figures in the managed `eda_figures` volume. |
| [`05_modeling/`](05_modeling/) | Model development, historical matching and retrieval benchmarks, model evaluation, and the local forecast demonstration. |
| [`06_representations/`](06_representations/) | Versioned releases for historical matches and forecasts. Both jobs validate output tables before writing their activation records. |
| [`08_final_analysis/`](08_final_analysis/) | Similarity communication figures and a walkthrough that reads the published evidence. |

## Forecast notebooks

- [Development and validation](05_modeling/01_run_forecast_baselines.py) runs five baselines,
  regularized linear regression, and gradient-boosted trees on the governed split. It publishes
  validation predictions and scorecards. Calibration and locked evaluation are separate stages.
- [Feature ablation](05_modeling/07_run_forecast_feature_ablation.py) measures the effect of
  feature families on training-fold evaluation. It records diagnostics outside the forecast
  serving workflow.
- [Finalization](05_modeling/10_finalize_forecast.py),
  [release evaluation](05_modeling/11_evaluate_forecast_release.py), and
  [final figures](05_modeling/12_render_forecast_final_evaluation.py) are jobs 504, 605, and 606.
  They fit the frozen specifications, calibrate one interval per model and horizon, assess
  later outcomes, and render the figures. [Forecast serving](06_representations/02_build_forecast_serving_products.py)
  is job 701.

## Historical-match notebooks

- [Historical validation](05_modeling/04_run_historical_analogue_baseline.py),
  [stability](05_modeling/05_run_analogue_audit_stability.py), and
  [representation selection](05_modeling/06_run_analogue_selection.py) test whether earlier
  tracts offer useful comparisons and how sensitive the matches are to design changes.
- [Current examples](05_modeling/07_run_current_analogue_retrieval.py),
  [the LSH benchmark](05_modeling/08_run_scalable_analogue_benchmark.py), and
  [the KD-tree benchmark](05_modeling/09_run_analogue_tree_benchmark.py) evaluate retrieval
  before the [national serving build](06_representations/01_build_analogue_serving_products.py).
- [The similarity walkthrough](08_final_analysis/01_similarity_model_walkthrough.py) follows a
  selected match through its inputs, evaluation, explanation, and later outcomes. It reads
  tables and figures rather than rerunning the models.

## Run the local forecast demonstration

Open [`06_local_forecast_demo.ipynb`](05_modeling/06_local_forecast_demo.ipynb) in a notebook
editor with a project Python kernel. From the repository root, install its dependencies with
`python -m pip install -e ".[local-forecast]"`.

The notebook pulls an authenticated 500-tract sample of the one-year training and validation
panel using the Databricks CLI when its local cache is missing. It fits scikit-learn models and
writes its cache and figures under the ignored `reports/generated/` directory. Use the
[forecast results guide](../docs/forecasting/evaluation_and_results.md) for the national Spark
model results.

At the top of a notebook, state its purpose, inputs, output grain, and what it publishes.
Keep secrets, raw national data, and personal paths out of committed cells and saved outputs.
