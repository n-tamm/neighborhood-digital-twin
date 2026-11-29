# Data Science Results

## Purpose

The application includes a dedicated Data Science Results tab so someone can understand the implemented
analysis without direct Databricks access. It is a project-level explanation rather than a
tract-specific dashboard. The page keeps three ideas separate:

1. which records are valid for longitudinal analysis;
2. how the two supervised forecast models compare with simple baselines; and
3. how historical communities are retrieved and evaluated.

The page does not train models, query evaluation tables, or recalculate metrics at runtime. It
renders reviewed copies of figures produced by the existing Databricks jobs. This makes the page
fast and prevents an application session from silently creating a different evaluation result.

## Page sequence

### Data foundation

The first section uses `01_tract_vintage_coverage.png` to explain why national source coverage is
not the same as model eligibility. The text distinguishes the 59,607-tract stable cohort used when
features cross the 2020 tract redesign from the broader current 2020-geography profile universe.
This section establishes the geographic limitation before any performance result is shown.

Source lineage:

- figure source: `06_tract_vintage_coverage.png`;
- accepted EDA build: `20261119T173921495940Z`;
- generating workflow: `401 Analysis | Visual EDA`.

### Forecasting

The forecasting section explains the cumulative FHFA single-family HPI target and compares the
project's regularized-linear and gradient-boosted-tree models at one and three years. A grouped
validation chart includes five simple baselines so readers can see whether model flexibility adds
value. State trend remains visible as a baseline; it is not treated as the three-year model.

The bundled validation values come from governed job-500 scorecards. Three reviewed figures from
job 606 build `forecast-final-20261122T163847149439Z` add later-period MAE, model-specific interval
coverage, and mean observed-versus-predicted change. The later-period result keeps both supervised
models visible: the one-year linear result carries a warning for trailing zero change, while both
three-year models clearly outperform zero change and state trend. The app does not recalculate
these metrics at runtime.

Source lineage:

- final figure job run: `346673047634854`;
- forecast finalization run: `29c68a5af1e74daab6e06ff7aa2aa9e9`;
- serving release: `forecast-20261122T164538152848Z`; and
- tracked assets: `02_forecast_validation_vs_locked_mae.png`,
  `03_forecast_interval_coverage.png`, and `04_forecast_observed_vs_predicted.png`.

The interval figure was regenerated for the app from the four governed evaluation rows. The
legend has its own space above the plot. The 90% line marks the target and the 80% line marks
the minimum coverage check. Hatching marks any missed evaluation check. The one-year linear
result is hatched because it trailed zero change on point error.

### Historical analogues

The similarity section first explains the method, then representation selection and stability,
then later-outcome utility and current coverage. Its four figures are:

- `05_similarity_workflow.png`;
- `06_similarity_stability_and_selection.png`;
- `07_analogue_outcome_utility.png`; and
- `08_current_analogue_coverage.png`.

The text states that weighted standardized distance retrieves ten distinct earlier tracts from a
time-safe candidate pool. Weighted matching is the application default because it was more
interpretable and had lower validation error than PCA. Bounded weight changes retained most
matches, while removing an entire feature family changes what the model considers similar.
The outcome figure compares both analogue estimates, both supervised forecasts, and the two
baselines on identical historical validation cases. State trend has the lowest error, and the
boosted trees also beat both analogue estimates at each horizon. The three-year distance-weighted
estimate beats linear regression in this sample. The later-period forecast comparison in the
Forecasting tab uses different cases. The approved serving release covers 46,719 of 85,528
current tracts at each supported horizon.

Source lineage:

- accepted figure build: `20261129T153738278635Z`;
- generating workflow: `800 Presentation | Similarity Communication Figures`;
- audit run: `d4957281b60a407a9dc0b1a84d7c9e57`;
- selection run: `dfb9b995774247948948882798e37e0c`;
- forecast validation run: `f51ad8ff85c44fe5bbd665b20520f6e4`;
- exact-tree run: `344fbe71819f4a779b36701a5fdaf7b8`;
- serving release: `analogue-20261121T163609734965Z`.

## Asset and refresh rule

The deployed copies and reviewed validation extract live in `app/assets/data_science/`. These
files are part of the Databricks App snapshot. Deploying the app starts that snapshot and leaves
evaluation and figure generation to their respective jobs.

The earlier analogue chart carried forward a job-602 comparison that omitted the boosted trees.
The refreshed job requires both supervised models. Job 800 also checks that their validation
run matches the one recorded with the finalized specifications before producing figures.

When an accepted upstream figure build changes:

1. rerun and validate the appropriate Databricks figure workflow;
2. visually inspect the governed output;
3. replace only the corresponding application asset with the accepted file;
4. update the build and run IDs in this document, the report evidence, and the on-page commentary
   if the findings changed; and
5. rerun the application tests, compare the packaged files against their accepted sources, and
   check the active deployment's immutable snapshot after release.

For the layout-adjusted interval chart, compare the four displayed values and the hatch against
the forecast evaluation records. Check the report's embedded figures and tables against the
same evidence before export.
