# Figure 3: Forecast Bias and Tail Error

**File:** `03_forecast_bias_and_tail_error.png`

## Question

Do state trend, regularized linear, and gradient-boosted trees make systematically signed errors
or have large misses hidden by their average MAE?

## Construction

The left panel shows mean signed annualized error, defined as actual minus predicted change.
Positive values indicate underprediction. The right panel shows the 90th-percentile absolute error
on the cumulative log-change scale. The plot compares state trend and both supervised project
models at one and three years.

## Current result

The validation plot shows that the one-year linear model underpredicts by about 3.3 annualized
percentage points on average and the gradient-boosted tree by about 3.9 points. It also shows
that the three-year linear model underpredicts by about 2.8 points. Mean signed error is therefore
a separate diagnostic from MAE.

## Limits

- Mean bias can hide offsetting positive and negative errors.
- A 90th percentile describes the tail threshold, not the single worst case.
- Annualized signed error and cumulative-log tail error use different but intentional scales.

**Source:** [`forecast_baseline_scorecard`](../../data/48_evaluation_forecast_baseline_scorecard.md)

**Residual convention:** [Forecasting module](../../forecasting/forecasting_module.md)
