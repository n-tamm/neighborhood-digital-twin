# Table Samples

[Data folder overview](../README.md) | [Table documentation](../../docs/data/README.md)

This folder contains small JSON Lines extracts from every implemented Databricks table. Each line
is one real development-table row serialized as JSON, and each file contains at most ten rows.
JSON Lines keeps data types and nulls clearer than a very wide CSV while remaining easy to inspect
in GitHub, Python, or a text editor.

The samples are intentionally small and should only be used to understand structure and naming.
They are not test fixtures, modeling inputs, or a replacement for the shared Delta tables. Binary
geometry is omitted because even a few encoded polygons would make the repository unnecessarily
large; those samples include the geometry's byte length instead.

The extracts were refreshed from the `workspace.neighborhood_twin_bronze`,
`neighborhood_twin_silver`, `neighborhood_twin_gold`, `neighborhood_twin_model`,
`neighborhood_twin_evaluation`, and `neighborhood_twin_quality` schemas through the November 11,
2026 scalable-analogue benchmark and the preceding model-readiness, baseline-modeling, and
visual-EDA builds. Table counts, quality histories, and source snapshots will continue to change
as the pipeline is rerun, so Databricks remains the authoritative source.

The [Reeds Lake report extract](report_kent_tract_123_case.json) is a separate figure input
from the November 21, 2026 analogue serving release. It contains published tract IDs, map
coordinates, match details, feature-family gaps, and observed FHFA HPI changes for the ten
matches used in Figure 3. The [figure guide](../../reports/FINAL_REPORT_FIGURES.md#rebuild-the-reeds-lake-analogue-figure)
shows how to render it locally or reconcile it against Databricks.

The [forecast split extract](report_forecast_split.jsonl) records the distinct start and outcome
years per horizon and role in model readiness build `20261119T161033445114Z`. The
[appendix figure command](../../reports/FINAL_REPORT_FIGURES.md#rebuild-the-forecast-split-figure)
uses those eight aggregate rows.
