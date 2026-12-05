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

Use a Databricks profile with read access to the app's data tables and permission to use its
SQL warehouse. Set `DATABRICKS_WAREHOUSE_ID` to that warehouse's ID from the Databricks
workspace. The report command reads the app's published rows and verifies that its analogue
release matches the table above.

```powershell
python -m pip install -e ".[app,local-forecast]"
$env:DATABRICKS_CONFIG_PROFILE = "neighborhood-twin"
$env:DATABRICKS_WAREHOUSE_ID = "<warehouse-id>"
python reports/render_figures.py kent-case --output reports/generated/kent_tract_123_case.png --save-case reports/generated/kent_tract_123_case.json
```

The case contains ten distinct matched tracts across six states, the five feature-family gaps
for the closest match, and four observed HPI values per match. The figure groups matches by
state and highlights Arapahoe County's 2017–2020 path. The map uses U.S. outlines distributed by
Plotly. [Plotly U.S. outlines](https://cdn.plot.ly/usa_110m.json)

Keep the exported case JSON with the submitted report artifacts so an app refresh cannot
change the case used in the report. To rebuild from that saved extract, run the
same command with `--case-input reports/generated/kent_tract_123_case.json` in place of
`--save-case`. Supply `--map-input` with a downloaded copy of `usa_110m.json` to render
without internet access.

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
