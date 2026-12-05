# `similarity_evaluation_figure_manifest`

[Back to the data documentation index](README.md)

- **Layer:** Model evaluation
- **Databricks table:**
  `workspace.neighborhood_twin_evaluation.similarity_evaluation_figure_manifest`
- **Sample:**
  [`data/samples/similarity_evaluation_figure_manifest.jsonl`](../../data/samples/similarity_evaluation_figure_manifest.jsonl)
- **Grain and key:** one rendered figure in the current similarity communication build.
- **Purpose:** connects each similarity figure to its managed-volume file, build time, case-study
  configuration, and source audit, selection, forecast validation, exact-tree, and serving lineage.

The manifest is overwritten only after all five expected files pass identity, lineage, and minimum
file-size checks. Figure directories are versioned by build ID, so replacing the current manifest
does not remove earlier builds. The manifest identifies the current matched set; selecting files
individually by modification time is not supported.

The case GEOID and horizon are repeated on every row because the fifth figure is a declared
communication example. They do not imply that the other four figures were calculated from that
one tract.

The current reviewed build is `20261129T153738278635Z`. It contains five files ranging from
154,297 to 355,293 bytes and points to analogue audit run
`d4957281b60a407a9dc0b1a84d7c9e57`, selection run
`dfb9b995774247948948882798e37e0c`, forecast validation run
`f51ad8ff85c44fe5bbd665b20520f6e4`, exact-tree run
`344fbe71819f4a779b36701a5fdaf7b8`, and serving release
`analogue-20261121T163609734965Z`. The sample lists all five files from this build.
