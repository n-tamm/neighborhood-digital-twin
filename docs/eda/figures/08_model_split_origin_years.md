# Figure 8: Independent Forecast-Origin Years

**File:** `08_model_split_origin_years.png`

## Question

How many independent forecast-origin years support training, validation, calibration, and locked
testing for each horizon?

## Construction

The heatmap counts distinct `forecast_origin_year` values in each horizon and frozen temporal
role. It intentionally counts years rather than tract rows.

## Interpretation

The current figure shows ten one-year training origins, six three-year training origins, and three
five-year training origins. It also shows two validation origins for one- and three-year horizons,
one calibration origin for each horizon, and one locked-test origin for each horizon. Longer
horizons have fewer independent market periods than their row counts suggest, because millions of
repeated tract rows add cross-sectional detail without creating new historical time periods.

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
