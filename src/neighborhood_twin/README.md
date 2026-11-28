# `neighborhood_twin` package

The notebooks call these modules to build tables, fit models, and validate releases. Keeping
that logic in the package lets the notebooks focus on job parameters, inputs, and publication.

| Area | Modules and responsibilities |
| --- | --- |
| Acquisition and source quality | [`data/`](data/) owns request definitions, immutable snapshots, manifests, and bronze writes. [`validate.py`](validate.py) profiles source coverage and integrity. |
| Clean sources and tract geography | [`transform.py`](transform.py) builds normalized FHFA and ACS tables. [`geography.py`](geography.py), [`connecticut.py`](connecticut.py), [`canonical.py`](canonical.py), and [`geography_hierarchy.py`](geography_hierarchy.py) handle tract vintages, identifiers, map geometry, and the geography hierarchy. |
| Gold and point-in-time data | [`products.py`](products.py) builds current profiles. [`historical.py`](historical.py) builds tract-year states and targets. [`model_readiness.py`](model_readiness.py) builds features, temporal splits, geographic holdouts, and the modeling panel. |
| EDA and metadata | [`exploration.py`](exploration.py) and [`visual_exploration.py`](visual_exploration.py) build analysis tables. [`metadata.py`](metadata.py) applies Unity Catalog descriptions and column comments. |
| Forecasting | [`forecasting.py`](forecasting.py) defines features, baselines, and supervised development models. [`forecast_finalization.py`](forecast_finalization.py), [`forecast_release.py`](forecast_release.py), and [`forecast_serving.py`](forecast_serving.py) handle frozen model evaluation, interval calibration, and publishing. |
| Historical matching | [`similarity.py`](similarity.py) provides the current-state baseline. [`historical_analogues.py`](historical_analogues.py) implements the time-safe comparison. The audit, stability, selection, and retrieval modules covered in the [similarity guide](../../docs/similarity/README.md) compare representations and search methods. |
| Historical matches in the app | [`analogue_serving_retrieval.py`](analogue_serving_retrieval.py) runs exact KD-tree retrieval. [`analogue_serving.py`](analogue_serving.py) builds the release, [`analogue_serving_enrichment.py`](analogue_serving_enrichment.py) adds explanations and observed paths, and [`similarity_visuals.py`](similarity_visuals.py) validates the presentation inputs. |

The [Streamlit app](../../app/README.md) consumes published tables through its own read-only
repository. Start with the [data guide](../../docs/data/README.md) for table grain and field
definitions and the [runbook](../../docs/PIPELINE_RUN_ORDER.md) for the job sequence.
