"""
AI Assistance:
OpenAI ChatGPT was used for code debugging, code generation, code/repo organization,
and code methodological brainstorming. All final modeling, implementation,
validation, commentary, and interpretation were performed and verified by the authors.
Model used: GPT-5 and GPT-6

Known-answer tests for application formatting and chart construction.
"""

from dataclasses import replace
from pathlib import Path

import pandas as pd
import pytest
import streamlit as st
from neighborhood_app.charts import (
    analogue_map_figure,
    county_tract_browser_map_figure,
    forecast_interval_figure,
    forecast_validation_comparison_figure,
    housing_mix_figure,
    hpi_history_figure,
    neighborhood_context_map_figure,
    state_browser_map_figure,
)
from neighborhood_app.data import NeighborhoodData, SampleNeighborhoodRepository
from neighborhood_app.ui import (
    availability_details,
    cumulative_percent_from_log_change,
    forecast_series_key_html,
    format_currency,
    format_integer,
    format_percent,
    format_signed_percent,
    format_square_miles,
    indexed_value_from_log_change,
    place_label,
    reference_amount_for_display,
    selected_geoid_from_map_event,
    selected_rank_from_table_event,
    selected_state_from_map_event,
    tract_browser_label,
)
from streamlit.testing.v1 import AppTest

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]


def test_hpi_chart_does_not_plot_unavailable_observations() -> None:
    """Missing FHFA values must remain absent instead of becoming a continuous invented path."""

    history = pd.DataFrame(
        {
            "observation_year": [2021, 2022, 2024],
            "hpi": [200.0, None, 225.0],
            "hpi_available": [True, False, True],
        }
    )

    figure = hpi_history_figure(history, reference_value=300_000)

    assert list(figure.data[0].x) == [2021, 2022, 2023, 2024]
    assert list(figure.data[0].y[[0, 3]]) == [200.0, 225.0]
    assert pd.isna(figure.data[0].y[1:3]).all()
    assert not figure.data[0].connectgaps
    assert list(figure.data[0].customdata[[0, 3], 0]) == pytest.approx(
        [266_666.67, 300_000.0], abs=0.01
    )
    assert len(figure.data) == 2
    assert figure.data[1].yaxis == "y2"
    assert not figure.data[1].showlegend
    assert pd.isna(figure.data[1].y[1:3]).all()
    assert figure.layout.yaxis2.title.text == "Illustrative dollar scale (anchored to 2024)"
    assert figure.layout.yaxis2.tickprefix == "$"


def test_forecast_chart_keeps_point_interval_and_baseline_distinct() -> None:
    """Both models should display uncertainty without blending into the baseline."""

    forecasts = pd.DataFrame(
        {
            "horizon_years": [1, 1, 3, 3],
            "target_end_year": [2026, 2026, 2028, 2028],
            "model_name": [
                "regularized_linear",
                "gradient_boosted_trees",
                "regularized_linear",
                "gradient_boosted_trees",
            ],
            "prediction_annualized_change_pct": [2.0, 2.4, 3.0, 3.3],
            "prediction_lower_annualized_change_pct": [-1.0, -0.5, 0.5, 0.8],
            "prediction_upper_annualized_change_pct": [5.0, 5.2, 5.5, 5.8],
            "prediction_cumulative_log_change": [0.0198, 0.0237, 0.0862, 0.0959],
            "prediction_lower_cumulative_log_change": [-0.0101, -0.0050, 0.0149, 0.0237],
            "prediction_upper_cumulative_log_change": [0.0488, 0.0507, 0.1522, 0.1648],
            "baseline_prediction_annualized_change_pct": [1.5, 1.5, 1.8, 1.8],
            "baseline_prediction_cumulative_log_change": [0.0149, 0.0149, 0.0525, 0.0525],
        }
    )

    figure = forecast_interval_figure(forecasts)

    assert len(figure.data) == 3
    assert [trace.type for trace in figure.data] == ["bar", "bar", "scatter"]
    assert {trace.name for trace in figure.data[:2]} == {
        "Regularized linear",
        "Gradient-boosted trees",
    }
    assert all(len(trace.y) == 2 for trace in figure.data[:2])
    assert all(len(trace.error_y.arrayminus) == 2 for trace in figure.data[:2])
    assert list(figure.data[2].x) == ["1-year\nthrough 2026", "3-year\nthrough 2028"]
    assert figure.layout.margin.l == 92
    assert figure.layout.margin.b == 55
    assert figure.layout.yaxis.automargin
    assert figure.layout.yaxis.title.text == "Estimated HPI change through target year"
    assert not figure.layout.showlegend
    assert {trace.name for trace in figure.data} == {
        "Regularized linear",
        "Gradient-boosted trees",
        "State-trend baseline",
    }


def test_validation_chart_keeps_supervised_models_and_baselines_visible() -> None:
    """The evaluation view should compare model results without relabeling a baseline."""

    scorecard = pd.DataFrame(
        {
            "model_name": [
                "regularized_linear",
                "gradient_boosted_trees",
                "state_current_trend",
            ]
            * 2,
            "horizon_years": [1, 1, 1, 3, 3, 3],
            "mae_log_change": [0.077, 0.073, 0.076, 0.103, 0.081, 0.067],
        }
    )

    figure = forecast_validation_comparison_figure(scorecard)

    assert len(figure.data) == 2
    assert {trace.name for trace in figure.data} == {"1-year", "3-year"}
    assert "State trend baseline" in set(figure.data[1].y)


def test_formatters_preserve_interpretable_units() -> None:
    """Current profile metrics should carry explicit currency and percentage units."""

    assert format_currency(63939) == "$63,939"
    assert format_integer(85528) == "85,528"
    assert format_percent(0.66559, value_is_share=True) == "66.6%"
    assert format_percent(3.24) == "3.2%"
    assert format_signed_percent(-3.24) == "-3.2%"
    assert format_square_miles(2_589_988.110336) == "1.0 sq mi"
    assert format_currency(None) == "Not available"


def test_hpi_display_translations_do_not_change_the_model_scale() -> None:
    """Display helpers should translate log change without altering a model prediction."""

    assert cumulative_percent_from_log_change(0.0) == pytest.approx(0.0)
    assert cumulative_percent_from_log_change(0.0953101798) == pytest.approx(10.0)
    assert indexed_value_from_log_change(250_000, 0.0953101798) == pytest.approx(275_000)
    assert indexed_value_from_log_change(None, 0.1) is None
    assert reference_amount_for_display(None) == 300_000
    assert reference_amount_for_display(10_000) == 50_000
    assert reference_amount_for_display(7_000_000) == 5_000_000
    series_key = forecast_series_key_html()
    assert "Regularized linear" in series_key
    assert "Gradient-boosted trees" in series_key
    assert "State-trend baseline" in series_key


def test_context_map_combines_visible_point_with_boundary_context() -> None:
    """The main view should retain a point at high level and boundaries after zooming."""

    geometry = (
        '{"type":"Polygon","coordinates":[['
        "[-86.5,32.4],[-86.4,32.4],[-86.4,32.5],[-86.5,32.5],[-86.5,32.4]"
        "]]}"
    )
    context = pd.DataFrame(
        [
            {
                "geoid_2020": "01001020300",
                "county_name": "Autauga County",
                "tract_name": "Census Tract 203",
                "minimum_longitude": -86.5,
                "minimum_latitude": 32.4,
                "maximum_longitude": -86.4,
                "maximum_latitude": 32.5,
                "geometry_geojson": geometry,
            }
        ]
    )
    profile = {
        "geoid_2020": "01001020300",
        "county_name": "Autauga County",
        "state_abbreviation": "AL",
        "tract_name": "Census Tract 203",
    }
    bounds = {str(key): value for key, value in context.iloc[0].to_dict().items()}

    figure = neighborhood_context_map_figure(profile, bounds, context)

    assert [trace.type for trace in figure.data] == [
        "choroplethmap",
        "choroplethmap",
        "scattermap",
    ]
    assert figure.data[1].locations == ("01001020300",)
    assert figure.data[2].marker.size == 15


def test_analogue_map_keeps_national_points_and_local_tract_outlines() -> None:
    """Historical matches must remain visible before their small polygons can be resolved."""

    geometry = (
        '{"type":"Polygon","coordinates":[['
        "[-86.5,32.4],[-86.4,32.4],[-86.4,32.5],[-86.5,32.5],[-86.5,32.4]"
        "]] }"
    )
    context = pd.DataFrame(
        [
            {
                "geoid_2020": "01001020300",
                "county_name": "Autauga County",
                "tract_name": "Census Tract 203",
                "minimum_longitude": -86.5,
                "minimum_latitude": 32.4,
                "maximum_longitude": -86.4,
                "maximum_latitude": 32.5,
                "geometry_geojson": geometry,
            }
        ]
    )
    profile = {
        "geoid_2020": "01001020300",
        "county_name": "Autauga County",
        "state_abbreviation": "AL",
        "tract_name": "Census Tract 203",
    }
    matches = pd.DataFrame(
        [
            {
                "candidate_geoid_2020": "06001000100",
                "candidate_county_name": "Alameda County",
                "candidate_state_abbreviation": "CA",
                "candidate_origin_year": 2019,
                "candidate_longitude": -122.25,
                "candidate_latitude": 37.80,
                "candidate_geometry_geojson": geometry,
                "similarity_distance": 0.72,
                "match_rank": 1,
            }
        ]
    )

    figure = analogue_map_figure(profile, context.iloc[0].to_dict(), context, matches)

    assert [trace.type for trace in figure.data] == [
        "choroplethmap",
        "scattermap",
        "choroplethmap",
        "scattermap",
    ]
    assert figure.data[1].mode == "markers+text"
    assert figure.data[1].customdata[0][0] == 1
    assert figure.layout.map.center.lon == pytest.approx(-96.5)
    assert figure.layout.map.center.lat == pytest.approx(38.5)
    assert figure.layout.map.zoom == pytest.approx(2.75)


def test_table_selection_resolves_to_one_match_rank() -> None:
    """The county table should be the only detailed-match selection authority."""

    table = pd.DataFrame([{"Rank": 2}, {"Rank": 4}])
    table_event = {"selection": {"rows": [1]}}

    assert selected_rank_from_table_event(table_event, table) == 4


def test_geography_map_events_resolve_state_and_tract_identifiers() -> None:
    """Map navigation should accept governed state and tract identifiers only."""

    state_event = {"selection": {"points": [{"location": "MI"}]}}
    tract_event = {"selection": {"points": [{"customdata": ["26125144200", "Oakland County"]}]}}

    assert selected_state_from_map_event(state_event) == "MI"
    assert selected_geoid_from_map_event(tract_event) == "26125144200"


def test_state_browser_map_encodes_coverage_without_scoring_quality() -> None:
    """The navigation map color should describe model coverage, not neighborhood quality."""

    states = pd.DataFrame(
        [
            {
                "state_abbreviation": "MI",
                "state_name": "Michigan",
                "tract_count": 100,
                "analogue_ready_tract_count": 55,
                "analogue_ready_share": 0.55,
                "forecast_ready_tract_count": 40,
                "forecast_ready_share": 0.40,
                "forecast_3_year_ready_tract_count": 0,
                "forecast_3_year_ready_share": 0.0,
            }
        ]
    )

    figure = state_browser_map_figure(states, "MI")

    assert [trace.type for trace in figure.data] == ["choropleth", "choropleth"]
    assert figure.data[0].locations == ("MI",)
    assert figure.data[0].z == (55.00000000000001,)
    assert figure.data[0].customdata[0][3] == 40
    assert figure.data[0].customdata[0][5] == 0
    assert figure.data[1].marker.line.width == 3.2


def test_county_tract_browser_map_supports_location_first_selection() -> None:
    """County browsing should expose tract locations and identifiers without requiring a GEOID."""

    tracts = pd.DataFrame(
        [
            {
                "geoid_2020": "01001020300",
                "tract_name": "Census Tract 203",
                "county_name": "Autauga County",
                "state_abbreviation": "AL",
                "population_total_estimate": 4433,
                "forecast_available": True,
                "forecast_3_year_available": False,
                "analogue_available": True,
                "minimum_longitude": -86.48,
                "minimum_latitude": 32.45,
                "maximum_longitude": -86.45,
                "maximum_latitude": 32.49,
            },
            {
                "geoid_2020": "01001020400",
                "tract_name": "Census Tract 204",
                "county_name": "Autauga County",
                "state_abbreviation": "AL",
                "population_total_estimate": 3812,
                "forecast_available": False,
                "forecast_3_year_available": False,
                "analogue_available": True,
                "minimum_longitude": -86.45,
                "minimum_latitude": 32.47,
                "maximum_longitude": -86.42,
                "maximum_latitude": 32.51,
            },
        ]
    )

    figure = county_tract_browser_map_figure(tracts, "01001020300")

    assert [trace.type for trace in figure.data] == ["scattermap", "scattermap"]
    assert figure.data[0].customdata[0][0] == "01001020300"
    assert figure.data[0].customdata[0][2] == "Autauga County"
    assert figure.data[0].customdata[0][6] == "Unavailable"
    assert figure.data[1].marker.color == "#F2B84B"


def test_place_label_keeps_geography_and_identifier_visible() -> None:
    """Search choices should not hide tract identity behind a generic place label."""

    label = place_label(
        {
            "county_name": "Autauga County",
            "state_abbreviation": "AL",
            "tract_name": "Census Tract 203",
            "geoid_2020": "01001020300",
            "population_total_estimate": 4433,
            "forecast_available": True,
            "forecast_3_year_available": False,
            "analogue_available": True,
        }
    )

    assert label == (
        "Autauga County, AL · Census Tract 203 · 4,433 residents · 1-year forecast available · "
        "no 3-year forecast · analogues available · GEOID 01001020300"
    )


def test_tract_browser_label_explains_place_without_requiring_geoid_knowledge() -> None:
    """County tract choices should expose population and both model states in plain language."""

    label = tract_browser_label(
        {
            "tract_name": "Census Tract 203",
            "county_name": "Autauga County",
            "state_abbreviation": "AL",
            "population_total_estimate": 4433,
            "forecast_available": False,
            "forecast_3_year_available": False,
            "analogue_available": True,
        }
    )

    assert label == (
        "Autauga County, AL · Census Tract 203 · 4,433 residents · 1-year forecast — · "
        "3-year forecast — · analogues ✓"
    )


def test_streamlit_app_starts_in_explicit_sample_mode(monkeypatch: pytest.MonkeyPatch) -> None:
    """The committed app should render locally without Databricks credentials or mock claims."""

    monkeypatch.setenv("NEIGHBORHOOD_TWIN_DATA_MODE", "sample")
    app = AppTest.from_file(str(REPOSITORY_ROOT / "app" / "streamlit_app.py"))
    app.run(timeout=30)

    assert not app.exception
    assert app.title[0].value.startswith("A neighborhood’s history")
    assert any(
        "Forecast data is not loaded in this app mode" in item.value for item in app.markdown
    )
    assert "Data Science Results" in [tab.label for tab in app.tabs]


def test_app_explains_absent_results_with_tract_source_evidence(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """Both tabs should explain a missing release-year index after screening passes."""

    load_sample = SampleNeighborhoodRepository.load_neighborhood

    def load_incomplete_tract(
        repository: SampleNeighborhoodRepository, geoid: str
    ) -> NeighborhoodData:
        """Keep the sample renderer offline and reproduce the observed coverage pattern."""

        data = load_sample(repository, geoid)
        history = data.history.copy()
        history.loc[history["observation_year"] == 2025, ["hpi", "hpi_available"]] = [None, False]
        return replace(
            data,
            profile={**data.profile, "median_gross_rent_estimate": None},
            history=history,
            availability=data.availability.assign(
                analogue_available=False,
                availability_reason="model_ready_market_features_unavailable",
            ),
            forecast_release={"serving_as_of_year": 2025, "horizons_csv": "1,3"},
            forecast_availability=pd.DataFrame(
                {
                    "horizon_years": [1, 3],
                    "forecast_available": [False, False],
                    "availability_reason": ["both_model_predictions_not_published"] * 2,
                }
            ),
        )

    monkeypatch.setenv("NEIGHBORHOOD_TWIN_DATA_MODE", "sample")
    monkeypatch.setattr(SampleNeighborhoodRepository, "load_neighborhood", load_incomplete_tract)
    st.cache_data.clear()
    try:
        app = AppTest.from_file(str(REPOSITORY_ROOT / "app" / "streamlit_app.py")).run(timeout=30)
    finally:
        st.cache_data.clear()

    assert not app.exception
    text = "\n".join(item.value for item in app.markdown)
    assert "Why 1-year and 3-year forecasts are unavailable" in text
    assert "historical matches are unavailable" in text
    assert text.count("The 2025 FHFA single-family home price index is missing") == 2
    assert text.count("The latest usable observation is from 2024") == 2
    assert "median gross rent" in text
    assert "Both forecast models need that starting value" in text
    assert "Historical matching needs that starting value" in text
    assert "A forecast starting in 2024 would cover different target years." in text
    assert "Starting in 2024 would match an earlier neighborhood profile." in text
    assert "model_ready_market_features_unavailable" not in text


def test_coverage_explanation_distinguishes_acs_screening_and_publication() -> None:
    """List confirmed Census gaps without guessing why an unexplained result was unpublished."""

    profile = {
        "acs_reference_period": "2020-2024",
        "similarity_feature_count": 7,
        "population_total_estimate": 0,
        "housing_units_total_estimate": 80,
        "median_household_income_estimate": None,
        "median_gross_rent_estimate": None,
    }
    release = {"serving_as_of_year": 2025}
    history = pd.DataFrame({"observation_year": [2025], "hpi": [200.0], "hpi_available": [True]})
    analogue = availability_details(
        profile, history, release, "insufficient_current_similarity_features", product="analogue"
    )
    assert "at least 8 of 12" in analogue[0]
    assert "total population" in analogue[1]
    assert "median household income, median gross rent" in analogue[2]
    assert all("home price index is missing" not in item for item in analogue)

    forecast = availability_details(
        profile, history, release, "both_model_predictions_not_published", product="forecast"
    )
    assert "does not identify a specific missing input" in forecast[0]
    assert "no evidence that these gaps blocked" in forecast[1]


def test_housing_mix_preserves_zero_and_omits_unavailable_shares() -> None:
    """A zero Census share is a real estimate and a missing share is absent from the chart."""

    figure = housing_mix_figure(
        {
            "single_family_share_estimate": 0.6,
            "multifamily_share_estimate": None,
            "mobile_home_share_estimate": 0.0,
            "other_structure_share_estimate": pd.NA,
        }
    )
    assert {trace.name: list(trace.x) for trace in figure.data} == {
        "Single-family": [60.0],
        "Mobile home": [0.0],
    }


def test_coverage_explanation_accepts_missing_numeric_inputs() -> None:
    """Missing release and profile values should keep the existing coverage explanations."""

    release = {"serving_as_of_year": None}
    history = pd.DataFrame({"observation_year": [2025], "hpi": [200.0], "hpi_available": [True]})
    forecast = availability_details(
        {"hpi_observation_count": pd.NA},
        history,
        release,
        "not_in_model_ready_cohort",
        product="forecast",
    )
    assert len(forecast) == 1
    assert "does not identify a specific missing input" in forecast[0]

    analogue = availability_details(
        {"population_total_estimate": None, "housing_units_total_estimate": pd.NA},
        history,
        release,
        "insufficient_current_similarity_features",
        product="analogue",
    )
    assert len(analogue) == 2
    assert "total population" in analogue[0]
    assert "total housing units" in analogue[1]


def test_missing_profile_and_boundary_keep_historical_evidence_visible(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    """The app should retain match outcomes when display information is absent."""

    load_sample = SampleNeighborhoodRepository.load_neighborhood

    def load_tract_with_gaps(
        repository: SampleNeighborhoodRepository, geoid: str
    ) -> NeighborhoodData:
        """Exercise absent display data without changing the known match and endpoint."""

        data = load_sample(repository, geoid)
        history = data.trajectories.copy()
        history.loc[history["trajectory_observation_year"] == 2017, [
            "trajectory_cumulative_change_pct", "trajectory_observed"
        ]] = [None, False]
        return replace(
            data,
            bounds={},
            profile={
                **data.profile,
                "acs_release_year": None,
                "has_current_acs_profile": False,
                "median_owner_occupied_value_estimate": None,
            },
            trajectories=history,
        )

    monkeypatch.setenv("NEIGHBORHOOD_TWIN_DATA_MODE", "sample")
    monkeypatch.setattr(SampleNeighborhoodRepository, "load_neighborhood", load_tract_with_gaps)
    st.cache_data.clear()
    try:
        app = AppTest.from_file(str(REPOSITORY_ROOT / "app" / "streamlit_app.py")).run(timeout=30)
    finally:
        st.cache_data.clear()

    assert not app.exception
    text = "\n".join(item.value for item in app.markdown)
    assert "no usable boundary for this tract" in text
    assert "could not link a current American Community Survey profile" in text
    assert "What happened afterward" in text
    assert "21.6% to 21.6%" in text
    captions = "\n".join(item.value for item in app.caption)
    assert "illustrative dollar scale needs a usable median" in captions
    assert "FHFA index is unavailable in 2017" in captions
