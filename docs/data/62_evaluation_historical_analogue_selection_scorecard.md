# `historical_analogue_selection_scorecard`

[Back to the data documentation index](README.md)

- **Layer:** Evaluation
- **Databricks table:** `workspace.neighborhood_twin_evaluation.historical_analogue_selection_scorecard`
- **Sample:** [historical_analogue_selection_scorecard.jsonl](../../data/samples/historical_analogue_selection_scorecard.jsonl)
- **Grain and key:** one prediction method, horizon, evaluation slice, and slice value.
- **Purpose:** measures later-outcome accuracy for analogue estimates and forecast comparators on
  the identical expanded validation queries.

Metrics include MAE, RMSE, median and 90th-percentile absolute error, signed bias, R-squared,
directional behavior, and skill over zero change. Results are sliced by time, region, transfer
role, modeling cohort, housing composition, community size, and ACS uncertainty.

Both supervised forecast models, state trend, zero change, and four analogue estimates use the
same historical validation cases at each horizon. The forecast validation run ID identifies the
source of the comparators. The [expanded evaluation](../similarity/expanded_evaluation.md) gives
the current MAE and explains how it differs from the separate later-period forecast scorecard.
