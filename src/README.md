# Source Code

Reusable pipeline and modeling logic lives under `src/neighborhood_twin/`. The source layout
makes notebooks and tests import the installed package. The app reads published serving tables
through its own data layer.

Start with the [package map](neighborhood_twin/README.md) to find the modules that implement each
stage. The [pipeline runbook](../docs/PIPELINE_RUN_ORDER.md) shows which Databricks jobs call them.
