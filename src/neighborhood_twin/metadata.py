"""
AI Assistance:
OpenAI ChatGPT was used for code debugging, code generation, code/repo organization,
and code methodological brainstorming. All final modeling, implementation,
validation, commentary, and interpretation were performed and verified by the authors.
Model used: GPT-5

Databricks table and column descriptions for the implemented data products.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any

from neighborhood_twin.data.databricks import qualified_name


@dataclass(frozen=True)
class TableMetadata:
    """Human-readable description and declared grain for one managed table."""

    description: str
    grain: str


TABLE_METADATA: dict[str, TableMetadata] = {
    "source_snapshot_manifest": TableMetadata(
        "Governed lineage, retrieval, licensing, and validation record for every source object.",
        "One row per immutable source snapshot.",
    ),
    "bronze_fhfa_tract_hpi": TableMetadata(
        "Source-shaped FHFA annual tract HPI records with immutable snapshot lineage.",
        "One row per source snapshot, tract GEOID, and observation year.",
    ),
    "bronze_acs5_tract": TableMetadata(
        "Source-shaped ACS five-year tract responses with estimates, "
        "margins of error, and lineage.",
        "One row per source snapshot, tract GEOID, and ACS release year.",
    ),
    "bronze_census_tract_relationship_2010_2020": TableMetadata(
        "Official Census source rows describing 2010-to-2020 tract land and water overlap.",
        "One row per unique 2010 tract and 2020 tract relationship edge.",
    ),
    "bronze_census_tract_display_geometry_2020": TableMetadata(
        "Parsed source attributes and WKB from the simplified 2020 tract cartographic archive.",
        "One row per displayable 2020 Census tract GEOID.",
    ),
    "bronze_census_connecticut_tract_reference": TableMetadata(
        "Source-shaped Connecticut tract identifiers and attributes from the reviewed 2020 "
        "and 2024 TIGER/Line archives.",
        "One row per source snapshot, geography vintage, and Connecticut tract GEOID.",
    ),
    "bronze_quality_metrics": TableMetadata(
        "Append-only validation and feasibility metrics for bronze data builds.",
        "One row per quality run, table, metric, and dimension.",
    ),
    "silver_fhfa_tract_year": TableMetadata(
        "Typed FHFA single-family HPI history with availability flags and build lineage.",
        "One row per 2020 Census tract GEOID and observation year.",
    ),
    "silver_acs_tract_measure": TableMetadata(
        "Primary normalized ACS product retaining estimate, uncertainty, definition, and lineage.",
        "One row per tract GEOID, ACS release year, and governed measure.",
    ),
    "silver_acs_measure_dictionary": TableMetadata(
        "Governed definitions and source codes for every selected ACS measure.",
        "One row per selected ACS measure.",
    ),
    "silver_acs_tract_year": TableMetadata(
        "Generated wide ACS convenience table with readable measures and housing ratios.",
        "One row per tract GEOID and ACS release year.",
    ),
    "silver_quality_metrics": TableMetadata(
        "Append-only validation, reconciliation, missingness, and coverage "
        "metrics for silver builds.",
        "One row per quality run, table, metric, and dimension.",
    ),
    "silver_tract_relationship_2010_2020": TableMetadata(
        "Typed tract relationship edges with mapping structure and conservative stability flags.",
        "One row per unique 2010 tract and 2020 tract relationship edge.",
    ),
    "silver_tract_display_geometry_2020": TableMetadata(
        "Simplified WKB tract geometry for application maps; not approved for spatial analysis.",
        "One row per displayable 2020 Census tract GEOID.",
    ),
    "silver_connecticut_tract_bridge_2020_2024": TableMetadata(
        "Audited one-to-one identity bridge for Connecticut non-water tracts affected by the "
        "change from counties to planning regions.",
        "One row per safely mapped 2020 and current Connecticut land tract pair.",
    ),
    "geography_quality_metrics": TableMetadata(
        "Append-only validation and coverage metrics for relationship, display geometry, and "
        "Connecticut bridge builds.",
        "One row per geography quality run, metric, and dimension.",
    ),
    "silver_canonical_tract_2020": TableMetadata(
        "Complete relationship-defined 2020 tract dimension with optional display geometry.",
        "One row per 2020 Census tract GEOID.",
    ),
    "silver_geography_country": TableMetadata(
        "Top level of the supported Census hierarchy for the United States.",
        "One row per supported country code.",
    ),
    "silver_geography_region": TableMetadata(
        "Four Census regions with their valid country parent.",
        "One row per Census region code.",
    ),
    "silver_geography_division": TableMetadata(
        "Nine Census divisions with their valid region and country parents.",
        "One row per Census division code.",
    ),
    "silver_geography_state": TableMetadata(
        "Fifty states and District of Columbia with valid division, region, and country parents.",
        "One row per supported state FIPS code.",
    ),
    "silver_geography_county": TableMetadata(
        "Canonical 2020 counties and county equivalents with their valid hierarchy parents.",
        "One row per supported 2020 county GEOID.",
    ),
    "silver_geography_tract_2020": TableMetadata(
        "Canonical supported tracts with the complete country-to-tract hierarchy.",
        "One row per supported canonical 2020 tract GEOID.",
    ),
    "canonical_geography_quality_metrics": TableMetadata(
        "Append-only reconciliation and coverage metrics for canonical tract builds.",
        "One row per canonical geography quality run and metric.",
    ),
    "geography_hierarchy_quality_metrics": TableMetadata(
        "Append-only integrity and reconciliation checks for the supported geography hierarchy.",
        "One row per hierarchy build, table, and quality metric.",
    ),
    "gold_tract_profile_current": TableMetadata(
        "Current national tract profile joining canonical geography, ACS context, "
        "and FHFA history.",
        "One row per 2020 Census tract GEOID.",
    ),
    "gold_similarity_candidate_current": TableMetadata(
        "Current tracts meeting the documented minimum feature-availability screen "
        "for similarity modeling.",
        "One row per candidate 2020 Census tract GEOID.",
    ),
    "gold_forecast_candidate_current": TableMetadata(
        "Current tracts with sufficient recent FHFA history for initial forecasting experiments.",
        "One row per candidate 2020 Census tract GEOID.",
    ),
    "gold_application_demo_tract": TableMetadata(
        "Small configurable state cohort for application development; it does not "
        "define final scope.",
        "One row per displayable current-profile tract in the configured demo states.",
    ),
    "gold_historical_tract_coverage": TableMetadata(
        "Release-level accounting of eligible and excluded ACS tracts under the governed "
        "2010-to-2020 alignment policy.",
        "One row per ACS release and geography-alignment outcome.",
    ),
    "gold_neighborhood_state_historical": TableMetadata(
        "Longitudinal ACS neighborhood states aligned to supported canonical 2020 tracts; "
        "pre-2020 releases retain only the conservative stable-tract subset.",
        "One row per canonical 2020 tract GEOID and ACS release year.",
    ),
    "gold_forecast_target_historical": TableMetadata(
        "Direct observed and explicitly censored FHFA single-family HPI outcomes for the "
        "configured forecast horizons.",
        "One row per canonical 2020 tract GEOID, forecast origin year, and horizon.",
    ),
    "gold_model_feature_historical": TableMetadata(
        "Raw point-in-time ACS, FHFA history, regional context, quality, and cohort fields "
        "available at each modeled forecast origin.",
        "One row per canonical 2020 tract GEOID and forecast origin year.",
    ),
    "gold_model_split_assignment": TableMetadata(
        "Frozen horizon-specific temporal roles and deterministic geographic holdout assignments "
        "for leakage-safe model development and evaluation.",
        "One row per canonical 2020 tract GEOID, forecast origin year, and horizon.",
    ),
    "gold_modeling_panel": TableMetadata(
        "Joined raw point-in-time features, direct FHFA targets, and frozen evaluation assignments "
        "without training-fitted preprocessing.",
        "One row per canonical 2020 tract GEOID, forecast origin year, and horizon.",
    ),
    "gold_model_readiness_summary": TableMetadata(
        "Compact row, tract, origin-year, target, cohort, and split-role summaries for model "
        "readiness and attrition review.",
        "One row per summary group, optional horizon, dimension name, and dimension value.",
    ),
    "gold_quality_metrics": TableMetadata(
        "Append-only integrity, reconciliation, and volume metrics for current gold products.",
        "One row per gold quality run, table, and metric.",
    ),
    "gold_eda_state_coverage": TableMetadata(
        "EDA checkpoint summarizing source and product eligibility across states.",
        "One row per state or state-equivalent FIPS code.",
    ),
    "gold_eda_acs_measure_quality": TableMetadata(
        "Current ACS missingness and relative-margin-of-error summary by governed measure.",
        "One row per governed ACS measure in the latest ingested release.",
    ),
    "gold_eda_fhfa_history": TableMetadata(
        "FHFA tract-history depth and usable-year coverage summarized by state.",
        "One row per state FIPS code represented in the FHFA source.",
    ),
    "gold_eda_horizon_feasibility": TableMetadata(
        "Availability and observed target distribution for tested FHFA forecast horizons.",
        "One row per state FIPS code and forecast horizon.",
    ),
    "eda_readiness_quality_metrics": TableMetadata(
        "Append-only publication checks for formal data-readiness and EDA summaries.",
        "One row per EDA readiness run, table, and metric.",
    ),
    "gold_eda_housing_coverage": TableMetadata(
        "FHFA and candidate coverage summarized across single-family housing-share bands.",
        "One row per governed housing-composition band.",
    ),
    "gold_eda_cohort_comparison": TableMetadata(
        "Current feature differences between forecast candidates and excluded current-ACS tracts.",
        "One row per governed comparison feature.",
    ),
    "gold_eda_hpi_temporal": TableMetadata(
        "Yearly FHFA annual-change distributions for the nation and configured pilot states.",
        "One row per geography scope and observation year.",
    ),
    "gold_eda_figure_manifest": TableMetadata(
        "Versioned inventory of report-ready EDA figures stored in the managed figure volume.",
        "One row per figure in the current visual EDA build.",
    ),
    "forecast_baseline_prediction": TableMetadata(
        "Validation-only predictions from fixed forecasting baselines, regularized linear, and "
        "gradient-boosted-tree forecasting candidates; locked temporal tests are deliberately "
        "absent.",
        "One row per tract, forecast origin, horizon, and forecasting method.",
    ),
    "forecast_baseline_scorecard": TableMetadata(
        "Forecast development metrics, bias, tail error, explanatory power, and baseline skill "
        "across overall, geography, cohort, housing-composition, and state slices.",
        "One row per model, horizon, slice name, and slice value.",
    ),
    "forecast_model_selection": TableMetadata(
        "Frozen regularized-linear and gradient-boosted-tree specifications with their "
        "validation evidence and estimator settings.",
        "One row per supervised model, active forecast horizon, and finalization run.",
    ),
    "forecast_calibration_prediction": TableMetadata(
        "Reserved-origin predictions used only to estimate the frozen forecast interval radius.",
        "One row per calibration tract, supervised model, and active forecast horizon.",
    ),
    "forecast_interval_calibration": TableMetadata(
        "Finite-sample absolute-residual interval settings estimated from development-state "
        "calibration rows.",
        "One row per supervised model, active forecast horizon, and finalization run.",
    ),
    "forecast_locked_test_prediction": TableMetadata(
        "Final point and interval predictions for the once-opened locked temporal tests.",
        "One row per evaluated tract, supervised model, and active forecast horizon.",
    ),
    "forecast_locked_test_scorecard": TableMetadata(
        "Final locked-test point error, bias, interval coverage, and interval-width diagnostics.",
        "One row per supervised model, horizon, evaluation slice, and slice value.",
    ),
    "forecast_evaluation_threshold": TableMetadata(
        "Evaluation status comparing each supervised model with zero change and the declared "
        "interval-coverage threshold; status does not replace or suppress a model.",
        "One row per supervised model, active forecast horizon, and finalization run.",
    ),
    "forecast_final_evaluation_figure_manifest": TableMetadata(
        "Versioned inventory of final forecast validation, locked-test, interval, and release "
        "decision figures.",
        "One row per figure in the current final forecast evaluation build.",
    ),
    "forecast_current_prediction": TableMetadata(
        "Current model-ready tract predictions from both frozen supervised model and interval "
        "contracts.",
        "One row per current model-ready tract, supervised model, and active forecast horizon.",
    ),
    "similarity_baseline_match": TableMetadata(
        "Reviewable current-state neighborhood matches from standardized raw and PCA "
        "representations.",
        "One row per query tract, representation, and match rank.",
    ),
    "similarity_baseline_summary": TableMetadata(
        "Separation, geographic diversity, overlap, and PCA coverage diagnostics for the initial "
        "similarity representations.",
        "One row per similarity representation and baseline run.",
    ),
    "historical_analogue_match": TableMetadata(
        "Time-safe ranked historical tract-year matches with observed later FHFA outcomes and "
        "query, candidate, representation, and MLflow lineage.",
        "One row per validation query, representation, and historical match rank.",
    ),
    "historical_analogue_prediction": TableMetadata(
        "Historical analogue outcome estimates and fixed forecast comparators evaluated on the "
        "same deterministic validation query sample.",
        "One row per validation query, horizon, and prediction method.",
    ),
    "historical_analogue_summary": TableMetadata(
        "Distance, geography, candidate-age, PCA, and representation-overlap diagnostics for "
        "time-safe historical analogue retrieval.",
        "One row per horizon, representation, and historical analogue run.",
    ),
    "historical_analogue_scorecard": TableMetadata(
        "Development error, bias, explanatory power, baseline skill, and coverage metrics for "
        "historical analogue estimates and matched forecast comparators.",
        "One row per prediction method, horizon, evaluation slice, and slice value.",
    ),
    "historical_analogue_audit_match": TableMetadata(
        "Ranked historical analogue matches under declared feature-weight, PCA, and "
        "candidate-uniqueness variants, with query-level retrieval exactness evidence.",
        "One row per validation query, audit variant, and match rank.",
    ),
    "historical_analogue_stability_summary": TableMetadata(
        "Query-level overlap, rank movement, outcome-estimate sensitivity, retrieval "
        "exactness, age, and geography diagnostics for historical analogue variants.",
        "One row per validation query and audit variant.",
    ),
    "historical_analogue_case_review": TableMetadata(
        "Deterministically selected historical analogue cases with the feature-level evidence "
        "needed for substantive human review.",
        "One row per selected validation query, baseline representation, and match rank.",
    ),
    "historical_analogue_selection_match": TableMetadata(
        "Expanded validation matches under weighted-standardized and PCA representations with "
        "one historical state retained per physical candidate tract.",
        "One row per expanded validation query, representation, and match rank.",
    ),
    "historical_analogue_selection_prediction": TableMetadata(
        "Analogue outcome estimates and forecast comparators evaluated on the same expanded "
        "validation query sample.",
        "One row per expanded validation query, horizon, and prediction method.",
    ),
    "historical_analogue_selection_summary": TableMetadata(
        "Retrieval distance, geography, candidate-age, overlap, and PCA diagnostics for the "
        "expanded historical analogue sample.",
        "One row per horizon, representation, and analogue selection run.",
    ),
    "historical_analogue_selection_scorecard": TableMetadata(
        "Expanded validation error, bias, tail, skill, housing-composition, community-size, and "
        "ACS-uncertainty evidence for analogue and forecast methods.",
        "One row per prediction method, horizon, evaluation slice, and slice value.",
    ),
    "historical_analogue_selection_coverage": TableMetadata(
        "Selected-versus-eligible validation query coverage across the declared sampling and "
        "interpretation dimensions.",
        "One row per horizon, coverage dimension, and dimension value.",
    ),
    "current_analogue_match": TableMetadata(
        "Exact weighted-standardized historical matches for selected neighborhoods at the "
        "latest model-ready year, excluding locked temporal-test outcomes.",
        "One row per current query tract, horizon, and historical match rank.",
    ),
    "current_analogue_summary": TableMetadata(
        "Descriptive outcome range, distance, age, and geographic diagnostics for each selected "
        "current neighborhood's historical matches.",
        "One row per current query tract and horizon.",
    ),
    "scalable_analogue_match": TableMetadata(
        "Exact-reference and random-projection LSH-shortlisted historical analogue matches using "
        "the same weighted representation and exact final distance.",
        "One row per benchmark query, horizon, retrieval configuration, and match rank.",
    ),
    "scalable_analogue_query_evaluation": TableMetadata(
        "Query-level retrieval fidelity, completeness, rank movement, and historical outcome "
        "drift for each LSH configuration versus exhaustive exact matching.",
        "One row per benchmark query, horizon, and approximate retrieval configuration.",
    ),
    "scalable_analogue_summary": TableMetadata(
        "Configuration-level recall, completeness, rank, outcome-drift, shortlist-size, and "
        "runtime evidence for scalable analogue retrieval selection.",
        "One row per horizon and exact or approximate retrieval configuration.",
    ),
    "scalable_analogue_coverage": TableMetadata(
        "Selected-versus-eligible current-query coverage across region, cohort, housing mix, "
        "community size, and ACS uncertainty.",
        "One row per benchmark coverage dimension and value.",
    ),
    "analogue_tree_benchmark_match": TableMetadata(
        "Exact KD-tree historical analogue matches for job-603 benchmark queries under the "
        "frozen weighted representation and distinct-community policy.",
        "One row per benchmark query, horizon, and historical match rank.",
    ),
    "analogue_tree_query_evaluation": TableMetadata(
        "Query-level exact-reference fidelity and historical-outcome reconciliation for indexed "
        "KD-tree retrieval.",
        "One row per benchmark query and horizon.",
    ),
    "analogue_tree_summary": TableMetadata(
        "Horizon-level KD-tree fidelity, construction, pruning, runtime, expansion, and storage "
        "evidence used for the production retrieval decision.",
        "One row per outcome horizon and indexed retrieval configuration.",
    ),
    "analogue_tree_scale_benchmark": TableMetadata(
        "Measured exact KD-tree query work for the job-603 sample, a deterministic intermediate "
        "sample, and every eligible current query.",
        "One row per horizon and declared current-query population.",
    ),
    "serving_analogue_match_current": TableMetadata(
        "Versioned exact historical matches approved for the current-neighborhood application.",
        "One row per serving release, current query tract, horizon, and match rank.",
    ),
    "serving_analogue_summary_current": TableMetadata(
        "Versioned descriptive outcome and distance summaries for approved current analogues.",
        "One row per serving release, current query tract, and horizon.",
    ),
    "serving_analogue_availability_current": TableMetadata(
        "Explicit current analogue availability, reason, and FHFA target-scope context.",
        "One row per serving release, current profile tract, and horizon.",
    ),
    "serving_analogue_explanation_current": TableMetadata(
        "Deterministic feature-family similarities and differences for approved current matches.",
        "One row per serving release, current query tract, horizon, and match rank.",
    ),
    "serving_analogue_trajectory_current": TableMetadata(
        "Aligned observed annual FHFA paths following each approved historical match.",
        "One row per serving release, current query, match rank, and trajectory-year offset.",
    ),
    "serving_forecast_current": TableMetadata(
        "Versioned current tract forecasts with calibrated intervals, baseline context, and "
        "evaluation context for application display.",
        "One row per serving release, current tract, supervised model, and forecast horizon.",
    ),
    "serving_forecast_availability_current": TableMetadata(
        "Explicit current forecast availability and unavailable reason for every profile tract.",
        "One row per serving release, current profile tract, and active forecast horizon.",
    ),
    "serving_release_manifest": TableMetadata(
        "Validated serving-table inventory whose rows activate an application release.",
        "One row per serving release, component, and published table.",
    ),
    "model_evaluation_figure_manifest": TableMetadata(
        "Versioned inventory of model-evaluation figures stored in the managed evaluation "
        "figure volume.",
        "One row per figure in the current model-evaluation build.",
    ),
    "similarity_evaluation_figure_manifest": TableMetadata(
        "Versioned inventory of similarity communication figures with audit, selection, "
        "retrieval, and serving lineage.",
        "One row per figure in the current similarity communication build.",
    ),
}

MODEL_TABLES = {
    "forecast_baseline_prediction",
    "forecast_model_selection",
    "forecast_calibration_prediction",
    "forecast_locked_test_prediction",
    "forecast_current_prediction",
    "similarity_baseline_match",
    "historical_analogue_match",
    "historical_analogue_prediction",
    "historical_analogue_audit_match",
    "historical_analogue_selection_match",
    "historical_analogue_selection_prediction",
    "current_analogue_match",
    "current_analogue_summary",
    "scalable_analogue_match",
    "analogue_tree_benchmark_match",
}

EVALUATION_TABLES = {
    "forecast_baseline_scorecard",
    "forecast_interval_calibration",
    "forecast_locked_test_scorecard",
    "forecast_evaluation_threshold",
    "forecast_final_evaluation_figure_manifest",
    "similarity_baseline_summary",
    "historical_analogue_summary",
    "historical_analogue_scorecard",
    "historical_analogue_stability_summary",
    "historical_analogue_case_review",
    "historical_analogue_selection_summary",
    "historical_analogue_selection_scorecard",
    "historical_analogue_selection_coverage",
    "scalable_analogue_query_evaluation",
    "scalable_analogue_summary",
    "scalable_analogue_coverage",
    "analogue_tree_query_evaluation",
    "analogue_tree_summary",
    "analogue_tree_scale_benchmark",
    "model_evaluation_figure_manifest",
    "similarity_evaluation_figure_manifest",
}

SERVING_TABLES = {
    "serving_analogue_match_current",
    "serving_analogue_summary_current",
    "serving_analogue_availability_current",
    "serving_analogue_explanation_current",
    "serving_analogue_trajectory_current",
    "serving_forecast_current",
    "serving_forecast_availability_current",
    "serving_release_manifest",
}

TABLE_LAYERS = {
    table: (
        "quality"
        if table.endswith("quality_metrics")
        else "model"
        if table in MODEL_TABLES
        else "evaluation"
        if table in EVALUATION_TABLES
        else "serving"
        if table in SERVING_TABLES
        else "bronze"
        if table == "source_snapshot_manifest" or table.startswith("bronze_")
        else "silver"
        if table.startswith("silver_")
        else "gold"
    )
    for table in TABLE_METADATA
}

COMMON_COLUMN_COMMENTS = {
    "geoid": "Eleven-character Census tract GEOID stored as text to preserve leading zeros.",
    "geoid_2010": "Eleven-character 2010 Census tract GEOID.",
    "geoid_2020": "Eleven-character 2020 Census tract GEOID.",
    "geoid_current": "Eleven-character current Census tract GEOID.",
    "acs_source_geoid": (
        "Tract GEOID used by the current ACS source before any governed geography bridge."
    ),
    "geography_vintage": "Year of the tract geography represented by the source row.",
    "state_fips": "Two-character state FIPS code.",
    "country_code": "Two-character ISO alpha-2 country code for the supported hierarchy.",
    "country_name": "Human-readable country name.",
    "region_code": "One-character Census region code.",
    "region_name": "Human-readable Census region name.",
    "division_code": "One-character Census division code.",
    "division_name": "Human-readable Census division name.",
    "state_abbreviation": "Two-character United States Postal Service state abbreviation.",
    "state_name": "Human-readable state or state-equivalent name.",
    "county_name": "Human-readable county or county-equivalent name.",
    "county_fips": "Three-character county FIPS code within a state.",
    "county_geoid": "Five-character state and county FIPS identifier.",
    "tract_code": "Six-character Census tract code within a county.",
    "tract_name": "Human-readable Census tract name supplied by the source.",
    "tract_label": "Census label for the tract.",
    "county_fips_2020": "Former three-character Connecticut county FIPS code in the 2020 file.",
    "county_fips_current": (
        "Three-character Connecticut planning-region county-equivalent FIPS code."
    ),
    "mapping_method": "Governed rule used to connect the two tract identities.",
    "geography_alignment_method": (
        "Governed direct, stable cross-vintage, bridge, or exclusion outcome used for the row."
    ),
    "geography_alignment_eligible": (
        "True when the source tract is permitted in the canonical historical state product."
    ),
    "acs_available_year": (
        "Conservative calendar year when the ACS release can enter annual retrospective models."
    ),
    "forecast_origin_year": "FHFA observation year at the start of the direct forecast target.",
    "horizon_years": "Number of calendar years between target origin and endpoint.",
    "target_end_year": "FHFA observation year used as the target endpoint.",
    "target_cumulative_log_change": (
        "Natural log of endpoint HPI divided by origin HPI when both are observed."
    ),
    "target_annualized_change_pct": (
        "Annualized percentage change implied by the cumulative FHFA HPI target."
    ),
    "target_is_observed": "True when both FHFA target endpoints are available and positive.",
    "target_censor_reason": "Explicit reason a horizon-specific target is unavailable.",
    "specification_rule": "Rule retaining both supervised models at each forecast horizon.",
    "model_mae_log_change": (
        "Mean absolute cumulative-log-change error for this supervised model and horizon."
    ),
    "models_meeting_evaluation_threshold_count": (
        "Number of the two supervised models meeting all declared evaluation thresholds."
    ),
    "models_with_evaluation_warnings": (
        "Supervised model names that miss at least one declared evaluation threshold."
    ),
    "meets_evaluation_thresholds": (
        "True when this supervised model and horizon meet all declared evaluation thresholds."
    ),
    "evaluation_warning_reason": (
        "Semicolon-separated thresholds missed, or meets_thresholds when none are missed."
    ),
    "forecast_evaluation_threshold_schema_version": (
        "Version of the model-specific forecast evaluation threshold contract."
    ),
    "published_model_count": "Number of supervised current predictions published for the tract.",
    "published_model_names": "Supervised model names published for the tract and horizon.",
    "prediction_lower_cumulative_log_change": (
        "Lower calibrated bound for cumulative FHFA HPI log change."
    ),
    "prediction_upper_cumulative_log_change": (
        "Upper calibrated bound for cumulative FHFA HPI log change."
    ),
    "prediction_lower_annualized_change_pct": (
        "Annualized percentage change implied by the lower interval bound."
    ),
    "prediction_upper_annualized_change_pct": (
        "Annualized percentage change implied by the upper interval bound."
    ),
    "nominal_coverage": "Declared target coverage of the calibrated prediction interval.",
    "empirical_interval_coverage": (
        "Observed share of evaluated targets contained by the calibrated interval."
    ),
    "interval_radius_cumulative_log_change": (
        "Finite-sample calibration quantile added to and subtracted from the point forecast."
    ),
    "calibration_observation_count": (
        "Development-state calibration residuals used to estimate the interval radius."
    ),
    "model_training_cutoff_year": (
        "Latest target endpoint permitted in training for this prediction; always before origin."
    ),
    "forecast_available": (
        "True when both supervised current forecast rows exist for the tract and horizon."
    ),
    "driver_summary": "Plain-language, noncausal explanation of the model evidence.",
    "driver_explanation_method": "Declared method supporting the displayed model explanation.",
    "modeling_cohort": (
        "Stable longitudinal cohort or broader post-2020-only cohort available to the row."
    ),
    "is_stable_longitudinal_cohort": (
        "True when the tract has a governed stable 2010-to-2020 boundary mapping."
    ),
    "uses_post_2020_broad_coverage": (
        "True when the selected ACS state comes from the broader 2020-geography period."
    ),
    "acs_measurement_age_years": (
        "Forecast origin year minus the conservative ACS availability year."
    ),
    "locked_test_origin_year": "Frozen final temporal-test forecast origin for the horizon.",
    "calibration_origin_year": (
        "Latest pre-test origin reserved for interval calibration under the frozen contract."
    ),
    "validation_start_origin_year": "First origin assigned to validation for the horizon.",
    "validation_end_origin_year": "Last origin assigned to validation for the horizon.",
    "temporal_role": (
        "Frozen training, validation, calibration, purged, test, or future-scoring assignment."
    ),
    "geographic_role": "Geographic development or deterministic held-out-state assignment.",
    "geographic_holdout_seed": "Seed used to reproduce the geographic holdout assignment.",
    "geographic_holdout_method": "Versioned method used to choose geographic holdout states.",
    "target_known_by_locked_test_origin": (
        "True when the target endpoint was observable by the locked test origin."
    ),
    "eligible_for_point_model_fit": (
        "True only for temporal-training rows outside the geographic holdout."
    ),
    "eligible_for_hyperparameter_selection": (
        "True for development-geography training or validation rows."
    ),
    "eligible_for_interval_calibration": (
        "True for the reserved calibration origin outside the geographic holdout."
    ),
    "eligible_for_locked_temporal_evaluation": (
        "True for rows at the horizon's frozen temporal-test origin."
    ),
    "eligible_for_geographic_evaluation": (
        "True for validation or locked-test rows in a held-out state."
    ),
    "hpi_history_observation_count": (
        "Usable FHFA HPI observations for the tract through and including the forecast origin."
    ),
    "hpi_history_gap_count": (
        "Calendar years without a usable FHFA HPI value inside the tract's observed history span."
    ),
    "hpi_change_1_year_pct": "Point-in-time one-year FHFA HPI percentage change.",
    "hpi_change_3_year_pct": "Point-in-time cumulative three-year FHFA HPI percentage change.",
    "hpi_change_5_year_pct": "Point-in-time cumulative five-year FHFA HPI percentage change.",
    "summary_group": "Governed category of model-readiness summary rows.",
    "dimension_name": "Field or coverage dimension summarized by the row.",
    "dimension_value": "Readable value within the summarized dimension.",
    "non_null_count": "Rows with a populated value for the summarized feature.",
    "non_null_rate": "Share of summarized rows with a populated feature value.",
    "observed_target_count": "Rows with an observed direct FHFA outcome in the summary group.",
    "observed_target_rate": "Share of summarized rows with an observed direct FHFA outcome.",
    "eligible_evaluation_count": "Rows eligible for the frozen temporal evaluation.",
    "eligible_evaluation_rate": "Share of summarized rows eligible for temporal evaluation.",
    "is_statistical_profile_safe": (
        "True only when the bridge permits a current tract profile to join to the 2020 identity."
    ),
    "observation_year": "Calendar year of the FHFA HPI observation.",
    "acs_release_year": "Year identifying the published ACS five-year release.",
    "acs_survey_start_year": "First year included in the ACS five-year survey window.",
    "acs_survey_end_year": "Last year included in the ACS five-year survey window.",
    "acs_reference_period": "Text representation of the ACS five-year survey window.",
    "estimate": "Published ACS estimate after documented special values are converted to null.",
    "margin_of_error": "Published ACS 90 percent margin of error paired with the estimate.",
    "relative_margin_of_error": "Margin of error divided by the absolute estimate when defined.",
    "measure_name": "Stable project name for a selected ACS measure.",
    "measure_label": "Readable label describing the selected measure.",
    "universe": "Population or housing universe to which the measure applies.",
    "unit": "Declared unit for the measure.",
    "hpi": "FHFA annual single-family house price index value.",
    "annual_change_pct": "FHFA annual percentage change; null remains distinct from zero change.",
    "hpi_available": "True when the FHFA HPI value is usable for this tract-year.",
    "annual_change_available": "True when the FHFA annual-change value is usable.",
    "latest_hpi_year": "Most recent year with a usable FHFA HPI value for the tract.",
    "latest_hpi": "Most recent usable FHFA annual single-family house price index value.",
    "latest_hpi_annual_change_pct": "Annual HPI percentage change paired with the latest HPI year.",
    "hpi_observation_count": "Number of years with a usable FHFA HPI value for the tract.",
    "hpi_first_year": "Earliest year with a usable FHFA HPI value for the tract.",
    "hpi_last_year": "Latest year with a usable FHFA HPI value for the tract.",
    "has_display_geometry": "True when simplified cartographic geometry is available for mapping.",
    "display_geometry_wkb": "Simplified cartographic geometry encoded as well-known binary.",
    "geometry_wkb": "Geometry encoded as well-known binary.",
    "display_geometry_role": "Declared permitted role of the attached display geometry.",
    "geometry_role": "Declared permitted role of the geometry.",
    "mapping_type": "Exact relationship structure: one-to-one, split, merge, or complex.",
    "source_land_share": "Relationship land overlap divided by 2010 source-tract land area.",
    "target_land_share": "Relationship land overlap divided by 2020 target-tract land area.",
    "is_stable_measure_mapping": "Conservative same-GEOID, two-sided 95 percent land-overlap flag.",
    "is_dominant_source_mapping": (
        "True for the largest source edge when land overlap is at least 95 percent."
    ),
    "validation_status": "Current source-snapshot validation state.",
    "source_snapshot_id": "Content-addressed identifier for the immutable source snapshot.",
    "source_retrieval_timestamp_utc": "UTC timestamp when the source snapshot was retrieved.",
    "source_file_path": "Governed Unity Catalog volume path for the source object.",
    "quality_run_id": "Identifier shared by metrics produced during one validation run.",
    "metric_group": "Quality category such as integrity, coverage, volume, or run summary.",
    "metric_name": "Stable programmatic name of the reported quality measure.",
    "metric_value": "Numeric value recorded for the quality measure.",
    "status": "Quality result: pass, warn, fail, or info.",
    "expectation": "Human-readable condition used to interpret the metric.",
    "notes": "Additional interpretation or limitation for the metric.",
    "has_current_acs_profile": "True when the tract has data in the latest ingested ACS release.",
    "has_fhfa_history": "True when at least one usable FHFA HPI observation exists for the tract.",
    "similarity_feature_count": (
        "Number of the 12 governed similarity inputs available for the tract."
    ),
    "similarity_candidate": (
        "True when current ACS, positive scale fields, and at least eight similarity "
        "inputs are available."
    ),
    "forecast_candidate": (
        "True when current ACS and at least ten recent usable FHFA HPI observations "
        "are available."
    ),
    "standardized_mean_difference": (
        "Difference between included and excluded means divided by their pooled standard deviation."
    ),
    "figure_purpose": "Decision or analytical question the figure is intended to support.",
    "byte_size": "Size of the rendered figure file in bytes.",
    "model_name": "Stable name of the forecasting model or fixed baseline.",
    "prediction_cumulative_log_change": (
        "Predicted natural log of endpoint HPI divided by origin HPI."
    ),
    "prediction_annualized_change_pct": (
        "Annualized percentage change implied by the cumulative model prediction."
    ),
    "residual_cumulative_log_change": "Observed minus predicted cumulative FHFA HPI log change.",
    "absolute_error_cumulative_log_change": (
        "Absolute observed-minus-predicted cumulative FHFA HPI log change."
    ),
    "residual_annualized_change_pct": (
        "Observed minus predicted annualized FHFA HPI percentage change."
    ),
    "absolute_error_annualized_change_pct": (
        "Absolute observed-minus-predicted annualized FHFA HPI percentage-point error."
    ),
    "evaluation_geography": "Development-state or held-out-state evaluation population.",
    "housing_composition_band": (
        "Interpretable band based on the ACS share of single-family housing units."
    ),
    "acs_uncertainty_band": (
        "Band based on the largest available relative margin of error among median household "
        "income, owner-occupied value, and gross rent."
    ),
    "slice_name": "Evaluation dimension used by this scorecard row.",
    "slice_value": "Evaluated value within the named scorecard dimension.",
    "observation_count": "Prediction rows included in the evaluation slice.",
    "tract_count": "Distinct Census tracts included in the evaluation slice.",
    "mae_log_change": "Mean absolute error on the cumulative FHFA HPI log-change target.",
    "rmse_log_change": "Root mean squared error on the cumulative FHFA HPI log-change target.",
    "median_absolute_error_log_change": (
        "Absolute error for a median analogue estimate, or the median absolute error across a "
        "declared evaluation slice."
    ),
    "p90_absolute_error_log_change": (
        "Ninetieth percentile absolute error on the cumulative FHFA HPI log-change target."
    ),
    "mean_error_log_change": (
        "Mean signed residual on the cumulative log-change scale; positive means underprediction."
    ),
    "error_standard_deviation_log_change": (
        "Sample standard deviation of signed cumulative log-change residuals."
    ),
    "mae_annualized_change_pct": (
        "Mean absolute error in annualized FHFA HPI percentage points."
    ),
    "rmse_annualized_change_pct": (
        "Root mean squared error in annualized FHFA HPI percentage points."
    ),
    "mean_error_annualized_change_pct": (
        "Mean signed annualized percentage-point error; positive means underprediction."
    ),
    "r_squared": "Coefficient of determination within the declared evaluation slice.",
    "mae_skill_vs_zero_change": (
        "Relative MAE improvement over the zero-change baseline; positive values are better."
    ),
    "rmse_skill_vs_zero_change": (
        "Relative RMSE improvement over the zero-change baseline; positive values are better."
    ),
    "directional_accuracy": "Share of predictions with the same change direction as the target.",
    "target_positive_share": "Share of observed targets with a positive cumulative log change.",
    "majority_direction_accuracy": (
        "Accuracy achieved by always predicting the majority target direction in the slice."
    ),
    "directional_accuracy_lift": (
        "Directional accuracy minus the majority-direction accuracy in the same slice."
    ),
    "query_geoid_2020": "Canonical 2020 tract GEOID used as the similarity query.",
    "query_origin_year": "Forecast-origin year represented by the historical analogue query.",
    "query_target_end_year": "Observed target endpoint year for the validation query.",
    "query_target_cumulative_log_change": (
        "Observed cumulative FHFA HPI log change used only after historical retrieval."
    ),
    "query_target_annualized_change_pct": (
        "Observed annualized FHFA HPI percentage change for the validation query."
    ),
    "query_state_abbreviation": "State abbreviation for the historical analogue query.",
    "query_county_name": "County name for the historical analogue query.",
    "query_region_name": "Census region for the historical analogue query.",
    "query_modeling_cohort": "Stable or post-2020-only cohort assigned to the query.",
    "query_temporal_role": (
        "Frozen temporal role of the query; development output requires validation."
    ),
    "query_geographic_role": "Development-state or held-out-state role of the query.",
    "candidate_geoid_2020": "Canonical 2020 tract GEOID returned as a historical analogue.",
    "candidate_origin_year": "Historical feature year represented by the candidate analogue.",
    "candidate_target_end_year": (
        "Candidate outcome endpoint, required to be no later than the query origin year."
    ),
    "candidate_target_cumulative_log_change": (
        "Observed later cumulative FHFA HPI log change for the historical candidate."
    ),
    "candidate_target_annualized_change_pct": (
        "Observed later annualized FHFA HPI percentage change for the historical candidate."
    ),
    "candidate_state_abbreviation": "State abbreviation for the historical candidate.",
    "candidate_county_name": "County name for the historical candidate.",
    "candidate_region_name": "Census region for the historical candidate.",
    "candidate_modeling_cohort": "Stable or post-2020-only cohort assigned to the candidate.",
    "candidate_age_years": "Query origin minus candidate origin in calendar years.",
    "match_geoid_2020": "Canonical 2020 tract GEOID returned as a similarity match.",
    "representation_name": "Standardized-raw or PCA representation used for retrieval.",
    "similarity_distance": "Euclidean distance in the named fitted representation.",
    "match_rank": "One-based nearest-neighbor rank within query and representation.",
    "prediction_method": "Stable name of the analogue estimate or forecast comparator.",
    "prediction_source": "Historical analogue or forecast-comparator source of the prediction.",
    "analogue_match_count": "Historical matches summarized into the analogue estimate.",
    "mean_similarity_distance": "Mean distance among the query's returned historical matches.",
    "analogue_outcome_p10_log_change": (
        "Tenth percentile observed cumulative log change among returned historical matches."
    ),
    "analogue_outcome_p90_log_change": (
        "Ninetieth percentile observed cumulative log change among returned historical matches."
    ),
    "mean_candidate_age_years": "Mean number of years between query and candidate origins.",
    "query_count": "Distinct sampled validation queries represented by the evaluation row.",
    "query_tract_count": "Distinct tract GEOIDs represented among sampled validation queries.",
    "pca_explained_variance": "Share of standardized feature variance retained by the PCA model.",
    "cross_state_match_share": "Share of matches located outside their query tract's state.",
    "mean_raw_pca_top_k_overlap": (
        "Mean number of returned neighbors shared by the raw and PCA top-k lists."
    ),
    "mean_raw_pca_top_k_overlap_share": (
        "Mean raw-versus-PCA neighbor overlap divided by the requested top-k count."
    ),
    "variant_name": "Stable name of the declared historical analogue audit variant.",
    "perturbation_kind": (
        "Variant category: baseline, small weight change, family ablation, PCA component "
        "count, or candidate uniqueness."
    ),
    "perturbed_family": "Feature family changed or removed by the audit variant, when applicable.",
    "family_factors_json": (
        "Ordered audit family factors serialized as JSON before per-feature weighting."
    ),
    "pca_components": "Number of PCA components used by the variant, when applicable.",
    "unique_candidate_tract": (
        "Whether the variant permits only one historical state per physical candidate tract."
    ),
    "candidate_shortlist_k": (
        "Maximum exact baseline candidates retained per query and representation before reranking."
    ),
    "baseline_shortlist_count": (
        "Actual number of exact baseline candidates retained for the query and representation."
    ),
    "baseline_shortlist_boundary_distance": (
        "Distance of the farthest retained exact baseline candidate for boundary certification."
    ),
    "variant_match_count": "Number of matches returned for the query and audit variant.",
    "variant_top_k_boundary_distance": (
        "Distance of the farthest returned top-k match under the audit variant."
    ),
    "excluded_candidate_distance_lower_bound": (
        "Mathematical lower bound on variant distance for candidates outside the exact baseline "
        "shortlist, when available."
    ),
    "exactness_certified": (
        "Whether the query-level retrieval is exact rather than only shortlist-based."
    ),
    "exactness_status": (
        "Readable classification of exact baseline, certified, exhaustive, or shortlist-based "
        "retrieval."
    ),
    "source_historical_analogue_run_id": (
        "MLflow run ID of the published historical analogue baseline used by the audit."
    ),
    "analogue_audit_run_id": "MLflow run ID of the analogue case-review and stability build.",
    "analogue_selection_run_id": (
        "MLflow run ID of the expanded historical analogue selection build."
    ),
    "selection_queries_per_group": (
        "Maximum deterministic queries selected per origin, Census region, and geographic role."
    ),
    "query_housing_composition_band": (
        "Readable single-family housing-share band assigned to the validation query."
    ),
    "query_community_size_band": (
        "Readable population band assigned to the validation query."
    ),
    "query_acs_uncertainty_band": (
        "Band based on the largest core ACS relative margin of error for the validation query."
    ),
    "eligible_query_count": (
        "Eligible validation tract-year queries in the horizon and dimension value."
    ),
    "eligible_query_tract_count": (
        "Distinct eligible validation tract GEOIDs in the horizon and dimension value."
    ),
    "selected_query_count": (
        "Selected expanded-evaluation tract-year queries in the horizon and dimension value."
    ),
    "selected_query_tract_count": (
        "Distinct selected expanded-evaluation tract GEOIDs in the horizon and dimension value."
    ),
    "eligible_query_share": (
        "Share of eligible horizon queries represented by the dimension value."
    ),
    "selected_query_share": (
        "Share of selected horizon queries represented by the dimension value."
    ),
    "selected_minus_eligible_share": (
        "Selected query share minus eligible query share for the dimension value."
    ),
    "coverage_status": (
        "Whether at least one expanded-evaluation query represents the eligible dimension value."
    ),
    "query_as_of_year": (
        "Latest model-ready calendar year represented by the selected current neighborhood."
    ),
    "query_forecast_end_year": (
        "Calendar endpoint implied by the query as-of year and outcome horizon."
    ),
    "query_model_readiness_build_id": (
        "Model-readiness build that supplied the selected current query features."
    ),
    "candidate_temporal_role": (
        "Frozen development role of the historical candidate; locked temporal tests are excluded."
    ),
    "candidate_model_readiness_build_id": (
        "Model-readiness build that supplied the historical candidate features and outcome."
    ),
    "locked_temporal_candidates_excluded": (
        "Whether retrieval explicitly excluded every locked temporal-test candidate row."
    ),
    "median_similarity_distance": (
        "Median weighted-standardized distance among the returned historical matches."
    ),
    "oldest_candidate_origin_year": (
        "Earliest feature-origin year represented among the returned historical matches."
    ),
    "newest_candidate_origin_year": (
        "Latest feature-origin year represented among the returned historical matches."
    ),
    "analogue_median_cumulative_change_pct": (
        "Cumulative percentage change implied by the median historical analogue log outcome."
    ),
    "analogue_inverse_distance_cumulative_change_pct": (
        "Cumulative percentage change implied by the inverse-distance historical outcome summary."
    ),
    "analogue_outcome_p10_cumulative_change_pct": (
        "Cumulative percentage change implied by the tenth-percentile historical outcome."
    ),
    "analogue_outcome_p90_cumulative_change_pct": (
        "Cumulative percentage change implied by the ninetieth-percentile historical outcome."
    ),
    "outcome_range_is_calibrated_interval": (
        "False for the descriptive analogue range; it is not a calibrated forecast interval."
    ),
    "analogue_role": "Required interpretation of analogue output relative to the primary forecast.",
    "current_analogue_run_id": (
        "MLflow run ID of the current-neighborhood historical analogue retrieval build."
    ),
    "current_analogue_as_of_year": (
        "As-of year applied consistently to every current query in the retrieval run."
    ),
    "retrieval_config_name": (
        "Stable exact-reference or LSH configuration name used to retrieve this result."
    ),
    "retrieval_method": (
        "Declared exhaustive, shortlisted, or exact indexed method used for retrieval."
    ),
    "lsh_bucket_length": (
        "Random-projection hash bucket width; null for exhaustive exact retrieval."
    ),
    "lsh_num_hash_tables": (
        "Number of deterministic random-projection hash tables; null for exhaustive retrieval."
    ),
    "approximate_match_count": (
        "Matches returned for the query and approximate configuration, up to the requested top-k."
    ),
    "approximate_candidate_tract_count": (
        "Distinct physical candidate tracts returned by the approximate configuration."
    ),
    "exact_top_k_overlap_count": (
        "Approximate candidates also present in the exhaustive exact top-k result."
    ),
    "exact_candidate_state_overlap_count": (
        "Approximate matches retaining both the exact candidate tract and historical origin year."
    ),
    "complete_top_k": (
        "Whether the approximate configuration returned the requested number of distinct matches."
    ),
    "exact_top_k_recall": (
        "Share of exhaustive exact top-k candidates recovered by the approximate result."
    ),
    "exact_candidate_state_recall": (
        "Share of exact top-k candidate tract-and-origin-year states recovered by the "
        "approximate result."
    ),
    "exact_top_three_retention_count": (
        "Exhaustive exact top-three candidates retained by the approximate result."
    ),
    "exact_top_three_retention_share": (
        "Share of the exhaustive exact top three retained by the approximate result."
    ),
    "approximate_analogue_median_log_change": (
        "Median historical outcome produced by the approximate match list."
    ),
    "approximate_analogue_inverse_distance_log_change": (
        "Inverse-distance historical outcome summary produced by the approximate match list."
    ),
    "exact_analogue_median_log_change": (
        "Median historical outcome produced by the exhaustive exact match list."
    ),
    "exact_analogue_inverse_distance_log_change": (
        "Inverse-distance historical outcome summary produced by the exhaustive exact match list."
    ),
    "median_outcome_drift_log_change": (
        "Approximate minus exact median historical outcome on the cumulative log-change scale."
    ),
    "inverse_distance_outcome_drift_log_change": (
        "Approximate minus exact inverse-distance outcome on the cumulative log-change scale."
    ),
    "complete_top_k_share": (
        "Share of benchmark queries receiving the requested number of distinct matches."
    ),
    "mean_exact_top_k_recall": (
        "Mean share of exhaustive exact top-k candidates recovered across benchmark queries."
    ),
    "p10_exact_top_k_recall": (
        "Tenth percentile query-level exact top-k recall for the configuration."
    ),
    "mean_exact_candidate_state_recall": (
        "Mean share of exact candidate tract-and-origin-year states retained across queries."
    ),
    "minimum_exact_candidate_state_recall": (
        "Lowest query-level exact candidate tract-and-origin-year retention for the configuration."
    ),
    "mean_top_k_jaccard_similarity": (
        "Mean intersection-over-union between approximate and exact top-k candidate sets."
    ),
    "mean_exact_top_three_retention_share": (
        "Mean share of exact top-three candidates retained by the approximate result."
    ),
    "mean_absolute_median_outcome_drift_log_change": (
        "Mean absolute approximate-versus-exact drift in the median historical outcome."
    ),
    "mean_absolute_inverse_distance_outcome_drift_log_change": (
        "Mean absolute approximate-versus-exact drift in the inverse-distance outcome summary."
    ),
    "shortlist_pair_count": (
        "Query-to-candidate pairs generated by the LSH shortlist before distinct-tract reranking."
    ),
    "retrieval_elapsed_seconds": (
        "Measured benchmark seconds for candidate generation and final retrieval materialization."
    ),
    "benchmark_queries_per_group": (
        "Maximum deterministic queries selected per Census-region and modeling-cohort group."
    ),
    "scalable_analogue_run_id": (
        "MLflow run ID of the scalable analogue retrieval benchmark."
    ),
    "scalable_analogue_as_of_year": (
        "Current model-ready year used for every query in the scalable retrieval benchmark."
    ),
    "retrieved_state_count": (
        "Candidate tract-year states requested from the index before distinct-tract reranking."
    ),
    "tree_expansion_count": (
        "Number of times the requested neighbor count doubled to resolve distinct tracts or ties."
    ),
    "tree_leaf_size": "Maximum leaf-size setting used to construct the exact KD-tree.",
    "tree_initial_neighbors": (
        "Candidate states initially requested before any distinct-tract or tie expansion."
    ),
    "tree_expansion_factor": (
        "Multiplier applied when the indexed candidate request requires expansion."
    ),
    "tree_query_batch_size": (
        "Current queries evaluated before resetting and accumulating the tree distance counter."
    ),
    "tree_build_elapsed_seconds": "Measured seconds required to construct the exact KD-tree.",
    "tree_array_bytes": (
        "Bytes occupied by the NumPy arrays returned from the fitted KD-tree structure."
    ),
    "current_eligible_query_count": (
        "Current model-ready tracts eligible for the historical-analogue representation."
    ),
    "candidate_state_count": "Historical tract-year states present in the indexed candidate pool.",
    "candidate_state_count_from_index": (
        "Historical tract-year states confirmed in the constructed index."
    ),
    "sample_name": "Stable name of the current-query population used for the scale measurement.",
    "possible_pair_count": (
        "Query count multiplied by candidate-state count for one exhaustive distance pass."
    ),
    "distance_computation_count": (
        "Distance computations reported by the KD-tree, including repeated work after expansion."
    ),
    "distance_computation_ratio": (
        "Reported KD-tree distance computations divided by one exhaustive query-candidate pass; "
        "it can exceed one when expansion repeats work."
    ),
    "query_elapsed_seconds": (
        "Measured seconds for indexed querying and distinct-community post-processing."
    ),
    "queries_per_second": "Current queries completed per measured indexed-query second.",
    "mean_retrieved_state_count": (
        "Mean candidate states requested from the index for each current query."
    ),
    "maximum_retrieved_state_count": (
        "Largest candidate-state request needed by any current query in the population."
    ),
    "expanded_query_share": (
        "Share of current queries that needed more than the initial candidate-state request."
    ),
    "maximum_tree_expansion_count": (
        "Largest number of candidate-request expansions needed by a current query."
    ),
    "minimum_exact_top_k_recall": (
        "Lowest query-level physical-community recall against the exhaustive exact reference."
    ),
    "analogue_tree_run_id": "MLflow run ID of the exact indexed analogue retrieval benchmark.",
    "analogue_tree_as_of_year": (
        "Current model-ready year used by the exact indexed retrieval benchmark."
    ),
    "serving_release_id": (
        "Immutable identifier shared by all tables in one validated application release."
    ),
    "serving_schema_version": "Executable serving-table contract version.",
    "serving_built_at_utc": "UTC timestamp when the serving release was built.",
    "serving_built_at_utc_text": (
        "ISO-formatted UTC build timestamp retained while creating the release manifest."
    ),
    "serving_as_of_year": "Latest model-ready year represented by this serving release.",
    "source_model_readiness_build_id": (
        "Model-readiness build used to construct this serving release."
    ),
    "source_analogue_tree_run_id": (
        "Validated job-604 MLflow run whose exact retrieval policy this release uses."
    ),
    "component_name": "Application component represented by the release-manifest row.",
    "table_name": "Managed table represented by the release-manifest row.",
    "row_count": "Validated row count published for the named serving table.",
    "horizons_csv": "Comma-separated outcome horizons included in the serving release.",
    "release_status": "Manifest publication status after all serving validations pass.",
    "analogue_available": "Whether a complete approved historical top-k is available.",
    "availability_reason": (
        "Plain-language machine-readable reason that an analogue result is available or absent."
    ),
    "target_representativeness_band": (
        "Housing-composition context for how broadly the FHFA single-family target represents "
        "the tract."
    ),
    "target_scope_note": (
        "Application-ready warning that describes the supported FHFA single-family outcome scope."
    ),
    "strongest_shared_family": (
        "Feature family with the smallest mean absolute standardized query-to-candidate gap."
    ),
    "strongest_shared_family_display_name": (
        "Readable label for the closest feature family."
    ),
    "strongest_shared_family_gap": (
        "Smallest family-level mean absolute standardized query-to-candidate gap."
    ),
    "second_shared_family": "Feature family with the second-smallest standardized gap.",
    "second_shared_family_display_name": (
        "Readable label for the second-closest feature family."
    ),
    "second_shared_family_gap": "Second-smallest family-level standardized gap.",
    "largest_difference_family": (
        "Feature family with the largest mean absolute standardized query-to-candidate gap."
    ),
    "largest_difference_family_display_name": (
        "Readable label for the most different feature family."
    ),
    "largest_difference_family_gap": "Largest family-level standardized gap.",
    "second_difference_family": "Feature family with the second-largest standardized gap.",
    "second_difference_family_display_name": (
        "Readable label for the second-most-different feature family."
    ),
    "second_difference_family_gap": "Second-largest family-level standardized gap.",
    "strongest_shared_feature_display_name": (
        "Readable label for the governed feature with the smallest standardized gap."
    ),
    "strongest_shared_query_value": (
        "Training-imputed unscaled query value for the closest governed feature."
    ),
    "strongest_shared_candidate_value": (
        "Training-imputed unscaled candidate value for the closest governed feature."
    ),
    "strongest_shared_standardized_gap": (
        "Absolute standardized gap for the closest governed feature."
    ),
    "largest_difference_feature_display_name": (
        "Readable label for the governed feature with the largest standardized gap."
    ),
    "largest_difference_query_value": (
        "Training-imputed unscaled query value for the most different governed feature."
    ),
    "largest_difference_candidate_value": (
        "Training-imputed unscaled candidate value for the most different governed feature."
    ),
    "largest_difference_standardized_gap": (
        "Absolute standardized gap for the most different governed feature."
    ),
    "query_imputed_feature_count": (
        "Number of query explanation features filled by the training-fitted imputer."
    ),
    "candidate_imputed_feature_count": (
        "Number of candidate explanation features filled by the training-fitted imputer."
    ),
    "explanation_scope_note": (
        "Application-ready warning that similarity explanations are descriptive, not causal."
    ),
    "trajectory_year_offset": "Years elapsed after the historical candidate origin.",
    "trajectory_observation_year": "Calendar year represented by the aligned path row.",
    "trajectory_hpi": "Observed FHFA single-family tract HPI at the aligned path year.",
    "trajectory_cumulative_log_change": (
        "Log FHFA HPI change from the historical candidate origin through this path year."
    ),
    "trajectory_cumulative_change_pct": (
        "Percentage FHFA HPI change from the candidate origin through this path year."
    ),
    "trajectory_observed": "Whether an observed FHFA HPI is available at this path offset.",
    "trajectory_path_complete": (
        "Whether every annual FHFA observation from candidate origin through horizon is present."
    ),
    "is_horizon_endpoint": "Whether this row is the declared analogue outcome endpoint.",
    "trajectory_source_snapshot_id": "FHFA source snapshot supporting this path observation.",
    "trajectory_role": "Machine-readable boundary for the descriptive historical path.",
    "trajectory_scope_note": (
        "Application-ready warning that the observed historical path is not a forecast."
    ),
    "top_k_overlap_count": (
        "Number of candidate tract-year states shared with the representation baseline top-k."
    ),
    "top_k_overlap_share": "Top-k overlap count divided by the declared top-k size.",
    "top_k_jaccard_similarity": (
        "Intersection divided by union for variant and representation-baseline top-k sets."
    ),
    "top_three_retention_count": (
        "Number of candidate tract-year states appearing in both baseline and variant top three."
    ),
    "top_three_retention_share": "Top-three retention count divided by three.",
    "mean_shared_rank_displacement": (
        "Mean absolute rank movement among candidate states shared by both top-k lists."
    ),
    "stability_band": (
        "Project review band based on top-k overlap: high, moderate, or low."
    ),
    "reference_variant_name": (
        "Baseline variant used as the query-level reference for stability comparisons."
    ),
    "distinct_candidate_tract_count": (
        "Number of distinct physical candidate tract GEOIDs represented in the returned matches."
    ),
    "analogue_median_log_change": (
        "Median observed cumulative FHFA HPI log change among the variant matches."
    ),
    "analogue_inverse_distance_log_change": (
        "Inverse-distance weighted observed cumulative FHFA HPI log change among variant matches."
    ),
    "inverse_distance_absolute_error_log_change": (
        "Absolute query outcome error for the variant inverse-distance analogue estimate."
    ),
    "median_estimate_change_log_change": (
        "Variant median analogue estimate minus its representation-baseline estimate."
    ),
    "inverse_distance_estimate_change_log_change": (
        "Variant inverse-distance estimate minus its representation-baseline estimate."
    ),
    "median_absolute_error_change_log_change": (
        "Variant median-estimate absolute error minus its representation-baseline error."
    ),
    "inverse_distance_absolute_error_change_log_change": (
        "Variant inverse-distance absolute error minus its representation-baseline error."
    ),
    "case_selection_reasons": (
        "Deterministic representative or diagnostic rules that selected the query for review."
    ),
    "analogue_feature_order": "Governed feature order corresponding to the case-review arrays.",
    "query_feature_values": "Unscaled governed analogue feature values for the query state.",
    "candidate_feature_values": (
        "Unscaled governed analogue feature values for the candidate historical state."
    ),
    "standardized_absolute_feature_differences": (
        "Absolute query-to-candidate gaps after training-only imputation and standardization."
    ),
    "strongest_shared_feature": (
        "Governed feature with the smallest absolute standardized query-to-candidate gap."
    ),
    "largest_difference_feature": (
        "Governed feature with the largest absolute standardized query-to-candidate gap."
    ),
    "same_county_match_share": (
        "Share of returned matches in the same state and county as the query tract."
    ),
    "p10_similarity_distance": "Tenth percentile match distance for the representation.",
    "p25_similarity_distance": "Twenty-fifth percentile match distance for the representation.",
    "p75_similarity_distance": "Seventy-fifth percentile match distance for the representation.",
    "p90_similarity_distance": "Ninetieth percentile match distance for the representation.",
    "similarity_distance_iqr": (
        "Interquartile range of returned match distances within the representation."
    ),
    "evaluation_build_id": "Identifier for the model-evaluation figure build.",
    "evaluation_built_at_utc": "UTC timestamp when the evaluation figure build completed.",
    "similarity_figure_build_id": "Identifier for the similarity communication figure build.",
    "similarity_figure_built_at_utc": (
        "UTC timestamp when the similarity communication figure build completed."
    ),
    "figure_sequence": "Display order of the figure within its governed matched set.",
    "figure_file_name": "Stable PNG file name within the versioned evaluation build directory.",
    "figure_title": "Human-readable title of the rendered figure.",
    "figure_path": "Managed-volume path containing the rendered evaluation figure.",
    "source_forecast_run_id": "Forecast MLflow run represented by the evaluation figure build.",
    "source_similarity_run_id": "Similarity MLflow run represented by the evaluation figure build.",
    "source_analogue_audit_run_id": (
        "Job-601 analogue audit run represented by the similarity figure build."
    ),
    "source_analogue_selection_run_id": (
        "Job-602 analogue selection run represented by the similarity figure build."
    ),
    "source_forecast_validation_run_id": (
        "Job-500 validation run supplying the forecast models and baselines scored on the "
        "expanded historical analogue queries."
    ),
    "source_serving_release_id": (
        "Complete schema-1.1 serving release represented by the similarity figure build."
    ),
    "case_query_geoid_2020": (
        "Current tract used for the declared communication case study in this figure build."
    ),
    "case_horizon_years": "Outcome horizon used by the declared communication case study.",
}


def column_comment(column: str) -> str:
    """Return a useful comment for explicit and generated table columns."""

    if column in COMMON_COLUMN_COMMENTS:
        return COMMON_COLUMN_COMMENTS[column]
    if column.endswith("_estimate_missing_reason"):
        return "Reason the associated ACS estimate is unavailable after source-code handling."
    if column.endswith("_margin_of_error_missing_reason"):
        return "Reason the associated ACS margin of error is unavailable."
    if column.endswith("_estimate"):
        return "Published or transparently derived ACS estimate; see the measure dictionary."
    if column.endswith("_margin_of_error"):
        return "Published ACS 90 percent margin of error for the associated estimate."
    if column.endswith("_moe"):
        return "Published ACS 90 percent margin of error paired with the named estimate."
    if column.endswith("_mean_absolute_standardized_gap"):
        return (
            "Mean absolute standardized query-to-candidate gap across the named feature family."
        )
    if column.endswith("_rate") or column.endswith("_share"):
        return (
            "Derived proportion on a zero-to-one scale unless the table description says otherwise."
        )
    if column.endswith("_build_id"):
        return "Identifier for the pipeline build that published this row."
    if column.endswith("_built_at_utc"):
        return "UTC timestamp when the publishing pipeline build completed."
    if column.endswith("_schema_version"):
        return "Version of the executable table contract used for this row."
    return f"{column.replace('_', ' ').capitalize()} as defined by this table's source contract."


def apply_table_metadata(
    spark: Any,
    *,
    catalog: str,
    schema: str | None = None,
    bronze_schema: str | None = None,
    silver_schema: str | None = None,
    gold_schema: str | None = None,
    model_schema: str | None = None,
    evaluation_schema: str | None = None,
    serving_schema: str | None = None,
    quality_schema: str | None = None,
) -> list[str]:
    """Apply idempotent table descriptions and column comments to existing managed tables."""

    if schema is not None:
        bronze_schema = schema
        silver_schema = schema
        gold_schema = schema
        model_schema = schema
        evaluation_schema = schema
        serving_schema = schema
        quality_schema = schema
    layer_schemas = {
        "bronze": bronze_schema,
        "silver": silver_schema,
        "gold": gold_schema,
        "model": model_schema,
        "evaluation": evaluation_schema,
        "serving": serving_schema,
        "quality": quality_schema,
    }
    if any(value is None for value in layer_schemas.values()):
        raise ValueError("Provide schema or all seven layer-specific schemas")

    updated: list[str] = []
    for table, metadata in TABLE_METADATA.items():
        table_schema = layer_schemas[TABLE_LAYERS[table]]
        raw_name = f"{catalog}.{table_schema}.{table}"
        if not spark.catalog.tableExists(raw_name):
            continue
        name = qualified_name(catalog, str(table_schema), table)
        description = f"{metadata.description} Grain: {metadata.grain}".replace("'", "''")
        spark.sql(f"COMMENT ON TABLE {name} IS '{description}'")
        for field in spark.table(raw_name).schema.fields:
            column = field.name
            if "`" in column:
                raise ValueError(f"Unsafe column identifier in {raw_name}: {column!r}")
            desired_comment = column_comment(column)
            if field.metadata.get("comment") == desired_comment:
                continue
            comment = desired_comment.replace("'", "''")
            spark.sql(f"ALTER TABLE {name} ALTER COLUMN `{column}` COMMENT '{comment}'")
        updated.append(raw_name)
    return updated
