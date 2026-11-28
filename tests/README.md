# Tests

Run the same checks as GitHub Actions from the repository root:

```powershell
python -m pip install -e ".[dev,app]"
python -m ruff check .
python -m mypy src app/neighborhood_app
python -m pytest
```

[`test_package.py`](test_package.py) checks package imports. [`unit/`](unit/) contains the
rest of the tracked suite, including source and geography contracts, point-in-time split
rules, forecast and exact-match behavior, and application tests.

| Area | Where to start |
| --- | --- |
| Acquisition and data contracts | [Acquisition](unit/test_acquisition.py), [ACS](unit/test_acs.py), [transforms](unit/test_transform.py), and [geography](unit/test_geography.py) |
| Model inputs and forecasts | [Model readiness](unit/test_model_readiness.py), [forecasting](unit/test_forecasting.py), and [finalization](unit/test_forecast_finalization.py) |
| Historical matching | [Time-safe retrieval](unit/test_historical_analogues.py), [stability](unit/test_analogue_audit.py), and [exact serving retrieval](unit/test_analogue_serving_retrieval.py) |
| Application | [Repository contracts](unit/test_app_data.py), [sample-mode startup and chart behavior](unit/test_app_presentation.py), and [Census address lookup](unit/test_app_geocoding.py) |

These checks run against small fixtures and mock services. The national Spark pipeline and
live serving tables are checked in Databricks. See the [runbook](../docs/PIPELINE_RUN_ORDER.md)
and [app deployment guide](../docs/application/deployment_and_testing.md) for those checks.
