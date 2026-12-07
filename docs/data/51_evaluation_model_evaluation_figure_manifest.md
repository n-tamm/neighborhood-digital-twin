# `model_evaluation_figure_manifest`

[Back to the data documentation index](README.md)

- **Layer:** Model evaluation
- **Databricks table:** `workspace.neighborhood_twin_evaluation.model_evaluation_figure_manifest`
- **Sample:** [model_evaluation_figure_manifest.jsonl](../../data/samples/model_evaluation_figure_manifest.jsonl)
- **Grain and key:** one rendered figure in the current evaluation build.
- **Purpose:** connects every published evaluation visual to its file, build timestamp, and source
  forecast and similarity run IDs.

The manifest is replaced only after all expected figures render and pass a minimum file-size
check. Figure files remain versioned in the evaluation schema's `model_evaluation_figures` managed
volume, so replacing the current manifest does not erase prior builds.

The current build is `20261121T204651124557Z`. It contains seven visually reviewed PNGs;
job run `213227950122594` published the current matched set. The tracked JSONL is a
point-in-time sample from an earlier build and should not be used to identify the current
volume files. See the [model evaluation figure guide](../../reports/MODEL_EVALUATION_FIGURES.md)
for the current inventory, findings, and reproduction instructions.
