# Final report figures

The report uses the builds below. A newer evaluation or app release can change the numbers.
When reproducing the submitted figures, match the recorded build or release before replacing
an image. Use `reports/generated/` for local exports.

| Panel | Figure | Source |
| --- | --- | --- |
| 1A | Tract vintage and coverage | Job 401, build `20261119T173921495940Z`, `06_tract_vintage_coverage.png`. [EDA guide](EDA_FIGURES.md) |
| 1B | Current model eligibility | Job 800, build `20261129T153738278635Z`, `04_current_analogue_coverage.png`. [Similarity guide](SIMILARITY_FIGURES.md) |
| 2A | Development and later-period forecast MAE | Job 606, build `forecast-final-20261122T163847149439Z`, `01_validation_vs_locked_mae.png`. [Model evaluation guide](MODEL_EVALUATION_FIGURES.md) |
| 2B | Later-period interval coverage | Finalization `29c68a5af1e74daab6e06ff7aa2aa9e9`. [Local reproduction](#rebuild-the-interval-coverage-chart) |
| 3 | Historical matches for Reeds Lake | Analogue release `analogue-20261121T163609734965Z`, three-year results for Kent County, Michigan, tract 123. [Local reproduction](#rebuild-the-reeds-lake-analogue-figure) |
| 4 | App Forecast and Historical Analogues screens | Forecast release `forecast-20261122T164538152848Z` and the analogue release above. [Screenshot steps](#capture-the-reeds-lake-app-screens) |
| B1 | Forecast starting years by purpose | Model readiness build `20261119T161033445114Z`. [Local reproduction](#rebuild-the-forecast-split-figure) |

Panels 1A, 1B, and 2A also have reviewed copies in [the app figure folder](../app/assets/data_science/).
The guides list the corresponding figure manifests and managed-volume locations.

## Rebuild the interval coverage chart

Run from the repository root. A Databricks connection is unnecessary.

```powershell
python -m pip install -e ".[local-forecast]"
python reports/render_figures.py forecast-coverage --output reports/generated/forecast_interval_coverage.png
```

The command uses the four rows in [the final threshold extract](../data/samples/forecast_evaluation_threshold.jsonl).
Look for 89.2% and 89.4% at one year and 97.2% and 94.3% at three years, with linear before
boosted trees. The hatched one-year linear result clears the interval coverage floor and
misses the separate comparison against zero-change MAE. The chart retains all four results.
After a figure-only code change, job 606 can rebuild the managed-volume copy from existing
evaluations. [Forecast run order](../docs/PIPELINE_RUN_ORDER.md#reproduce-the-frozen-forecast-outputs)

## Rebuild the Reeds Lake analogue figure

The [Reeds Lake extract](../data/samples/report_kent_tract_123_case.json) was verified against the
published Databricks release. To rebuild the report figure from it, run these commands from the
repository root.

```powershell
python -m pip install -e ".[local-forecast]"
python reports/render_figures.py kent-case --case-input data/samples/report_kent_tract_123_case.json --output reports/generated/kent_tract_123_case.png
```

The command downloads U.S. state outlines distributed by Plotly. Supply `--map-input` with a
local copy of the outline file to run without an internet connection. [Plotly U.S. outlines](https://cdn.plot.ly/usa_110m.json)

To verify the extract against Databricks, use a profile with app-table read access and permission
to use its SQL warehouse. The live command checks the serving release before rendering.

```powershell
python -m pip install -e ".[app,local-forecast]"
$env:DATABRICKS_CONFIG_PROFILE = "neighborhood-twin"
$env:DATABRICKS_WAREHOUSE_ID = "<warehouse-id>"
python reports/render_figures.py kent-case --output reports/generated/kent_tract_123_case.png --save-case reports/generated/kent_tract_123_case.json
```

The case contains ten matches across six states and all 40 observations in their three-year
paths. The closest match, Arapahoe County, rose 12.5% from 2017 to 2020. The ten outcomes had a
19.9% median and a 9.5% to 26.6% 10th–90th percentile range. These values use interpolation on
the observed percentage changes, as the app does. The serving summary table uses approximate
quantiles on the log-change scale. [Serving summary table](../docs/data/75_serving_analogue_summary_current.md)

## Capture the Reeds Lake app screens

1. Open the deployed app with the releases listed above. Use a desktop browser at 100% zoom.
2. Find `26081012300` or browse Michigan → Kent County → Census tract 123. Verify the tract label
   before taking either capture.
3. Open **Forecast** and capture the three-year section showing both model ranges and the
   state-trend benchmark, with the tract header and chart legend in view. Save it as
   `reports/generated/kent_tract_123_forecast.png`.
4. Open **Historical Analogues**, select **3 years**, and capture the match map and observed
   outcome summary with the tract header. Save it as `reports/generated/kent_tract_123_analogues.png`.
5. Keep the capture date and both serving release IDs with the exported report. Check that
   state trend is labeled as a baseline, the forecast ranges show a possible decline, and
   the analogue view shows ten matches across six states.

The screenshots show the presentation of the case. The model scorecards and Figures 2–3
provide the analytical evidence for the report's conclusions.

## Rebuild the forecast split figure

```powershell
python -m pip install -e ".[local-forecast]"
python reports/render_figures.py forecast-split --output reports/generated/forecast_temporal_split.png
```

The [split extract](../data/samples/report_forecast_split.jsonl) contains the distinct forecast
starting and outcome years for the four roles at each active horizon. It was checked against
the published split table. The blocks describe assigned development and evaluation years.
For calibration and later evaluation, finalization fits the fixed models on known labels whose
endpoints precede each scoring start. [Split table](../docs/data/44_gold_model_split_assignment.md)
