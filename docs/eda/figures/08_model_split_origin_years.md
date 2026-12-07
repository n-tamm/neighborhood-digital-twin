# Figure 8: Independent Forecast-Origin Years

**File:** `08_model_split_origin_years.png`

## Question

How many independent forecast-origin years support training, validation, calibration, and locked
testing for each horizon?

## Construction

The heatmap counts distinct `forecast_origin_year` values in each horizon and frozen temporal
role. It intentionally counts years rather than tract rows.

## Interpretation

The original figure showed nine one-year training origins, three three-year origins, and only two
five-year origins under the earlier calendar-decade restriction. That arbitrary restriction has
since been removed. The durable interpretation remains: longer horizons have fewer independent
market periods than their row counts suggest, because millions of repeated tract rows add
cross-sectional detail without creating new historical time periods. The final report uses a
[forecast split timeline](../../../reports/FINAL_REPORT_FIGURES.md#rebuild-the-forecast-split-figure)
from the verified November 19 split.

Calibration and locked-test cells show reserved data. Their presence in the assignment contract
does not mean those outcomes were used for model choice. The finalization workflow opened the
later-period rows only after both supervised model specifications and the interval method were
frozen.

## Limits

- The figure counts periods but does not show how different the economic conditions are among
  those periods.
- One origin can contain many tracts with spatially correlated outcomes.
- The five-year limitation cannot be solved by adding a more complex algorithm.

**Source contract:** [`gold_model_split_assignment`](../../data/44_gold_model_split_assignment.md)

**Detailed design:** [Forecast target and split design](../../forecasting/target_and_split_design.md)
