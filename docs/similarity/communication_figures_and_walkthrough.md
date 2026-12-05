# Similarity Communication Figures and Walkthrough

## Purpose

The similarity system now has enough separate evaluation and serving products that no single
table or early diagnostic can explain it. Job 800 creates a matched five-figure set for the final
report, standups, and application design. The companion walkthrough notebook presents those
figures in the same order as the method itself.

The workflow reads published evidence only. It does not retrain preprocessing, adjust feature
weights, retrieve new neighbors, select a different representation, or open locked temporal-test
rows.

## Governed inputs

The build combines four stages of evidence:

- job 601 stability results, including small weight changes, family ablations, PCA variations,
  and the distinct-community rule;
- job 602 expanded-validation scorecards used to choose weighted standardized matching over PCA
  and compare analogue outcomes with forecast methods;
- job 604 national exact-tree scale measurements; and
- the latest complete job-700 schema-1.1 serving release, including availability, explanations,
  and annual historical paths.

The manifest records one run or release identifier from each stage. Publication stops if a source
contains multiple current run IDs or if no serving release has all five validated manifest rows.

## Figure set

1. **Similarity workflow:** explains the five feature families, training-only preprocessing,
   time-safe candidate rule, exact distinct-community retrieval, explanations, and application
   interpretation.
2. **Stability and representation selection:** shows the distribution of top-ten retention under
   declared model changes and the weighted-versus-PCA later-outcome comparison.
3. **Outcome utility** compares both weighted analogue summaries with regularized linear
   regression, boosted trees, state trend, and zero change on the same validation queries.
4. **Current availability:** shows the available population and every governed unavailable-result
   reason at one and three years.
5. **Michigan case study:** locates ten historical matches, shows the top match's five family
   gaps, and aligns the ten observed post-match FHFA paths by elapsed year.

Every figure answers one question and carries an interpretation note. A file is rejected when it
does not match the fixed name and sequence, is smaller than 20,000 bytes, or lacks consistent
audit, selection, tree, and serving lineage.

## Case-study selection

The default example is the Reeds Lake area in Kent County, Michigan, Census tract 123
(`26081012300`), at the three-year horizon. Its ten matches span six states, and the reviewed
paths have all four annual observations. This is the case used in the final report.
[Reeds Lake case and reproduction instructions](../../reports/FINAL_REPORT_FIGURES.md#rebuild-the-reeds-lake-analogue-figure)

The map uses the project's display-only Census tract geometry to locate the query and candidates.
Geometry is not used to calculate similarity, proximity, or model features. Plotly's standard
[`scattergeo` geographic projection](https://plotly.com/python/reference/scattergeo/) supplies the
presentation basemap; no map code was copied from another project.

## Walkthrough sequence

[`01_similarity_model_walkthrough.py`](../../notebooks/08_final_analysis/01_similarity_model_walkthrough.py)
is designed to be opened during a standup. It proceeds through:

1. the five-table release contract;
2. the twelve features, training-only imputation and scaling, family balancing, and weighted
   Euclidean distance;
3. the time-safe candidate pool, exact nearest-neighbor retrieval, and distinct-community rule;
4. the combined evaluation framework and stability and representation evidence;
5. MAE, RMSE, and bias evidence for analogue-versus-forecast utility;
6. national current availability;
7. exact indexed scale;
8. one application-style case; and
9. interpretation limits.

Short speaking callouts are included at the points where the distinction between similarity,
historical outcome evidence, and forecasting is most likely to be lost. The notebook reads the
current figure manifest and governed tables. When the manifest's case image belongs to another
tract or horizon, the notebook displays the selected matches and their trajectory rows.

## Operational boundary

Run job 800 after jobs 601, 602, 604, and 700 contain the approved evidence. A style-only revision
requires job 800 but not model or serving refreshes. If any upstream representation, evaluation,
or serving release changes, refresh the relevant upstream jobs first so the new figure manifest
records one coherent set of lineage IDs. Run job 900 afterward to apply metadata to the manifest.

## Validated live result

Job 800 run `1119453252796932` completed successfully in 63 seconds and published build
`20261129T153738278635Z`. The manifest contains the expected five rows and one coherent set of
source identifiers:

- audit run `d4957281b60a407a9dc0b1a84d7c9e57`;
- selection run `dfb9b995774247948948882798e37e0c`;
- forecast validation run `f51ad8ff85c44fe5bbd665b20520f6e4`;
- exact-tree run `344fbe71819f4a779b36701a5fdaf7b8`; and
- serving release `analogue-20261121T163609734965Z`.

The files range from 154,297 to 355,293 bytes. The outcome figure includes both supervised
models. That November 29 build still records the Oakland County demonstration case.

The final set makes four project decisions visible: weighted matching is the default; bounded
weight changes are stable but family ablations are not minor changes; analogue outcomes are useful
context but not the strongest forecast; and the complete method is available for 46,719 of 85,528
current canonical tracts at each supported horizon. The Michigan example then shows what one
available result looks like without turning it into a national performance claim.

See the report-facing [similarity figure guide](../../reports/SIMILARITY_FIGURES.md) for the file
inventory, speaking sequence, and reproduction commands.
