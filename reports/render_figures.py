"""Rebuild the submission-specific figures from versioned project evidence.

AI Assistance:
OpenAI ChatGPT was used for code debugging, code generation, code/repo organization,
and code methodological brainstorming. All final modeling, implementation,
validation, commentary, and interpretation were performed and verified by the authors.
Model used: GPT-6
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from collections.abc import Sequence
from dataclasses import replace
from math import isfinite
from pathlib import Path
from statistics import mean, median
from typing import Any
from urllib.request import urlopen

from matplotlib import pyplot as plt
from matplotlib.patches import Patch
from matplotlib.ticker import PercentFormatter

from neighborhood_twin.report_figures import forecast_interval_figure

ROOT = Path(__file__).resolve().parents[1]
COVERAGE_SAMPLE = ROOT / "data" / "samples" / "forecast_evaluation_threshold.jsonl"
COVERAGE_RUN = "29c68a5af1e74daab6e06ff7aa2aa9e9"
SPLIT_SAMPLE = ROOT / "data" / "samples" / "report_forecast_split.jsonl"
SPLIT_BUILD = "20261119T161033445114Z"
SPLIT_ROLES = {
    "training": ("Development training", "#21665E"),
    "validation": ("Validation", "#3776AB"),
    "calibration": ("Interval calibration", "#C68824"),
    "locked_temporal_test": ("Later evaluation", "#684A92"),
}
KENT_GEOID = "26081012300"
ANALOGUE_RELEASE = "analogue-20261121T163609734965Z"
MAP_SOURCE = "https://cdn.plot.ly/usa_110m.json"
FAMILY_FIELDS = {
    "community_scale": "Community scale",
    "occupancy_tenure": "Occupancy and tenure",
    "housing_structure": "Housing structure",
    "affordability": "Affordability",
    "market_trajectory": "Recent market trajectory",
}


def save_coverage(output: Path) -> None:
    """Write report Figure 2B from the checked-in final evaluation extract."""

    rows = [json.loads(line) for line in COVERAGE_SAMPLE.read_text(encoding="utf-8").splitlines()]
    if {row["forecast_final_run_id"] for row in rows} != {COVERAGE_RUN}:
        raise ValueError(f"Report Figure 2B requires forecast finalization {COVERAGE_RUN}.")
    figure = forecast_interval_figure(rows)
    figure.savefig(output, dpi=190, bbox_inches="tight", facecolor="white")
    plt.close(figure)


def save_forecast_split(output: Path) -> None:
    """Render the report's development assignments by forecast starting year."""

    rows = [json.loads(line) for line in SPLIT_SAMPLE.read_text(encoding="utf-8").splitlines()]
    assignments = {(row["horizon_years"], row["temporal_role"]): row for row in rows}
    expected = {(horizon, role) for horizon in (1, 3) for role in SPLIT_ROLES}
    if len(rows) != len(expected) or set(assignments) != expected:
        raise ValueError("The split extract must have each role for both published horizons.")
    if {row["model_readiness_build_id"] for row in rows} != {SPLIT_BUILD}:
        raise ValueError(f"The report split requires model-readiness build {SPLIT_BUILD}.")
    for (horizon, _), row in assignments.items():
        origins = row["origins"]
        if not origins or origins != sorted(set(origins)):
            raise ValueError("Forecast starting years must be present, ordered, and unique.")
        if [year + horizon for year in origins] != row["endpoints"]:
            raise ValueError("Forecast split outcome years must match their horizon.")

    years = sorted({year for row in rows for year in row["origins"]})
    color = "#17324D"
    muted = "#536778"
    figure, axis = plt.subplots(figsize=(12, 3.4), facecolor="white")
    for position, horizon in zip((1, 0), (1, 3), strict=True):
        for role, (_, fill) in SPLIT_ROLES.items():
            origins = assignments[horizon, role]["origins"]
            axis.barh(
                position,
                0.83,
                left=[year - 0.415 for year in origins],
                height=0.52,
                color=fill,
            )
    axis.set_yticks([1, 0], ["1 year", "3 years"])
    axis.set_xticks(range(years[0], years[-1] + 1))
    axis.set_xlim(years[0] - 0.5, years[-1] + 0.5)
    axis.set_ylim(-0.53, 1.53)
    axis.set_xlabel("Forecast starting year", color=color, fontsize=13, labelpad=9)
    axis.tick_params(colors=color, labelsize=12, length=0, pad=7)
    axis.spines[["left", "right", "top"]].set_visible(False)
    axis.spines["bottom"].set_color("#A9BAC6")
    axis.set_axisbelow(True)
    axis.grid(axis="x", color="#E6EDF1", linewidth=0.7)
    figure.suptitle(
        "Forecast years by purpose",
        x=0.105,
        y=0.96,
        ha="left",
        color=color,
        fontsize=19,
        fontweight="bold",
    )
    figure.legend(
        handles=[Patch(facecolor=fill, label=label) for label, fill in SPLIT_ROLES.values()],
        loc="upper left",
        bbox_to_anchor=(0.105, 0.83),
        borderaxespad=0,
        ncols=4,
        frameon=False,
        fontsize=11,
    )
    figure.text(
        0.105,
        0.04,
        "Source: model-readiness split assignments. Blocks show forecast starts.",
        color=muted,
        fontsize=10,
    )
    figure.subplots_adjust(left=0.105, right=0.98, top=0.67, bottom=0.27)
    figure.savefig(output, dpi=190, facecolor="white")
    plt.close(figure)


def fetch_kent_case() -> dict[str, Any]:
    """Read the selected tract from the same release-aware repository as the app.

    Requires the Databricks SDK profile and a warehouse ID in the environment.
    Only aggregate values needed by the report are retained in the snapshot.
    """

    sys.path.insert(0, str(ROOT / "app"))
    from neighborhood_app.data import (  # type: ignore[import-not-found]
        AppSettings,
        DatabricksNeighborhoodRepository,
        DatabricksSqlExecutor,
    )

    settings = replace(AppSettings.from_environment(), data_mode="live")
    settings.validate()
    assert settings.warehouse_id is not None
    repository = DatabricksNeighborhoodRepository(
        settings, DatabricksSqlExecutor(settings.warehouse_id)
    )
    data = repository.load_neighborhood(KENT_GEOID)
    release_id = data.release["serving_release_id"]
    if release_id != ANALOGUE_RELEASE:
        raise ValueError(
            f"Report Figure 3 requires {ANALOGUE_RELEASE}; active release is {release_id}."
        )
    matches = data.matches.loc[data.matches["horizon_years"] == 3].sort_values("match_rank")
    trajectories = data.trajectories.loc[data.trajectories["horizon_years"] == 3]
    if not data.horizon_available(3) or data.bounds.get("geoid_2020") != KENT_GEOID:
        raise ValueError("Reeds Lake is missing the three-year analogue result or tract geometry.")
    if len(matches) != 10:
        raise ValueError("The published Reeds Lake result does not contain ten matches.")
    match_columns = [
        "match_rank",
        "candidate_geoid_2020",
        "candidate_county_name",
        "candidate_state_abbreviation",
        "candidate_origin_year",
        "candidate_target_end_year",
        "candidate_longitude",
        "candidate_latitude",
    ]
    path_columns = [
        "match_rank",
        "trajectory_year_offset",
        "trajectory_observed",
        "trajectory_cumulative_change_pct",
    ]
    closest = matches.iloc[0]
    return {
        "query_geoid_2020": KENT_GEOID,
        "serving_release_id": release_id,
        "horizon_years": 3,
        "query_longitude": (data.bounds["minimum_longitude"] + data.bounds["maximum_longitude"])
        / 2,
        "query_latitude": (data.bounds["minimum_latitude"] + data.bounds["maximum_latitude"]) / 2,
        "matches": matches[match_columns].to_dict("records"),
        "trajectories": trajectories[path_columns].to_dict("records"),
        "closest_match_gaps": {
            label: float(closest[f"{field}_mean_absolute_standardized_gap"])
            for field, label in FAMILY_FIELDS.items()
        },
    }


def kent_paths(case: dict[str, Any]) -> list[list[float]]:
    """Validate the report selection and return its observed paths in match-rank order."""

    if (case["query_geoid_2020"], case["serving_release_id"], case["horizon_years"]) != (
        KENT_GEOID,
        ANALOGUE_RELEASE,
        3,
    ):
        raise ValueError("Report Figure 3 requires the pinned Reeds Lake three-year selection.")
    matches = case["matches"]
    if [row["match_rank"] for row in matches] != list(range(1, 11)):
        raise ValueError("The Reeds Lake case requires ten ranked historical matches.")
    geoids = {row["candidate_geoid_2020"] for row in matches}
    if len(geoids) != 10 or KENT_GEOID in geoids:
        raise ValueError("The Reeds Lake case requires ten distinct historical communities.")
    by_rank_and_offset = {
        (row["match_rank"], row["trajectory_year_offset"]): row["trajectory_cumulative_change_pct"]
        for row in case["trajectories"]
        if row["trajectory_observed"]
    }
    expected = {(rank, offset) for rank in range(1, 11) for offset in range(4)}
    if set(by_rank_and_offset) != expected or len(case["trajectories"]) != len(expected):
        raise ValueError("The Reeds Lake case requires four observed values for every match.")
    paths = [
        [float(by_rank_and_offset[rank, offset]) for offset in range(4)] for rank in range(1, 11)
    ]
    values = [
        case["query_longitude"],
        case["query_latitude"],
        *case["closest_match_gaps"].values(),
        *(
            row[coordinate]
            for row in matches
            for coordinate in (
                "candidate_longitude",
                "candidate_latitude",
            )
        ),
        *(value for path in paths for value in path),
    ]
    if not all(isfinite(float(value)) for value in values):
        raise ValueError("The Reeds Lake case contains a non-finite plotted value.")
    if set(case["closest_match_gaps"]) != set(FAMILY_FIELDS.values()):
        raise ValueError("The Reeds Lake case requires all five feature families.")
    return paths


def state_outlines(topology: dict[str, Any]) -> list[list[tuple[float, float]]]:
    """Decode the exterior boundaries of the contiguous states and D.C. from Plotly TopoJSON."""

    x_scale, y_scale = topology["transform"]["scale"]
    x_offset, y_offset = topology["transform"]["translate"]
    arcs = []
    for arc in topology["arcs"]:
        x = y = 0
        points = []
        for dx, dy in arc:
            x += dx
            y += dy
            points.append((x * x_scale + x_offset, y * y_scale + y_offset))
        arcs.append(points)
    outlines = []
    for state in topology["objects"]["subunits"]["geometries"]:
        if state["id"] in {"AK", "HI"}:
            continue
        polygons = [state["arcs"]] if state["type"] == "Polygon" else state["arcs"]
        for exterior, *_holes in polygons:
            outline: list[tuple[float, float]] = []
            for arc_index in exterior:
                points = arcs[arc_index] if arc_index >= 0 else arcs[~arc_index][::-1]
                outline.extend(points if not outline else points[1:])
            outlines.append(outline)
    return outlines


def save_kent_case(case: dict[str, Any], map_path: Path | None, output: Path) -> None:
    """Write report Figure 3 from the ten matched tracts and their observed outcomes."""

    paths = kent_paths(case)
    if map_path is None:
        with urlopen(MAP_SOURCE, timeout=20) as source:
            topology = json.load(source)
    else:
        topology = json.loads(map_path.read_text(encoding="utf-8"))

    navy, muted, grid = "#17324D", "#5F6B76", "#D8DEE4"
    figure = plt.figure(figsize=(15, 8.9), facecolor="white")
    figure.text(
        0.05,
        0.951,
        "Kent County, Michigan  /  Census tract 123",
        size=24,
        weight="bold",
        color=navy,
    )
    matches = case["matches"]
    counts = Counter(row["candidate_state_abbreviation"] for row in matches)
    figure.text(
        0.05,
        0.911,
        f"Ten historical matches for the Reeds Lake area across {len(counts)} states",
        size=14,
        color=muted,
    )
    axes = figure.add_gridspec(
        2, 2, left=0.08, right=0.96, bottom=0.10, top=0.85, wspace=0.46, hspace=0.38
    )
    map_axis = figure.add_subplot(axes[0, 0])
    map_axis.set_title("A   Historical matches by state", loc="left", weight="bold", color=navy)
    for outline in state_outlines(topology):
        x, y = zip(*outline, strict=True)
        map_axis.fill(x, y, linewidth=0.6, edgecolor="#A6B8C6", facecolor="#EDF2F4")
    map_axis.set(xlim=(-126, -66), ylim=(24, 50.2), aspect=1.2)
    map_axis.set_axis_off()
    for state, count in counts.items():
        group = [row for row in matches if row["candidate_state_abbreviation"] == state]
        x = mean(row["candidate_longitude"] for row in group)
        y = mean(row["candidate_latitude"] for row in group)
        x_offset, y_offset = {"OR": (0, 10), "NY": (10, 8), "NC": (16, -11)}.get(state, (0, -16))
        map_axis.scatter(x, y, c="#EBB650", edgecolors="#856117", zorder=3)
        map_axis.annotate(
            f"{state}: {count}",
            (x, y),
            xytext=(x_offset, y_offset),
            textcoords="offset points",
            ha="center",
            color=navy,
            weight="bold",
            bbox={"facecolor": "#FFF4DA", "edgecolor": "#EBB650", "boxstyle": "round,pad=0.2"},
        )
    map_axis.scatter(
        case["query_longitude"],
        case["query_latitude"],
        c="#A92E47",
        marker="*",
        s=180,
        edgecolors="white",
        zorder=4,
        label="Kent tract 123",
    )
    map_axis.legend(loc="lower left", frameon=False)

    closest = matches[0]
    gaps_axis = figure.add_subplot(axes[0, 1])
    gaps_axis.set_title(
        f"B   Closest match: {closest['candidate_county_name']}, "
        f"{closest['candidate_state_abbreviation']}",
        loc="left",
        weight="bold",
        color=navy,
    )
    gaps = sorted(case["closest_match_gaps"].items(), key=lambda item: item[1], reverse=True)
    labels, values = zip(*gaps, strict=True)
    bars = gaps_axis.barh(
        labels,
        values,
        color=["#A6B8C6", "#91B0B8", "#91B0B8", "#67A4A2", "#087D75"],
    )
    gaps_axis.set(
        xlim=(0, max(values) * 1.32), xlabel="Mean standardized gap (smaller is more alike)"
    )
    gaps_axis.bar_label(bars, fmt="%.2f", padding=5, color=navy)

    path_axis = figure.add_subplot(axes[1, :])
    path_axis.set_title(
        "C   Observed single-family HPI change after each historical match",
        loc="left",
        weight="bold",
        color=navy,
    )
    offsets = range(4)
    for path in paths[1:]:
        path_axis.plot(offsets, path, color="#A6B8C6", alpha=0.85, marker="o", markersize=3)
    period = f"{closest['candidate_origin_year']} to {closest['candidate_target_end_year']}"
    path_axis.plot(
        offsets,
        paths[0],
        color="#204B77",
        linewidth=2.8,
        marker="o",
        label=f"Closest match: {closest['candidate_county_name']}, {period}",
    )
    path_axis.plot(
        offsets,
        [median(values) for values in zip(*paths, strict=True)],
        color=navy,
        linewidth=2.4,
        linestyle="--",
        label="Median of ten observed paths",
    )
    path_axis.set(xticks=list(offsets), xlabel="Years since historical match")
    path_axis.yaxis.set_major_formatter(PercentFormatter(xmax=100))
    path_axis.axhline(0, color="#869CAB", linewidth=1)
    path_axis.legend(loc="upper left", frameon=False)
    gaps_axis.grid(axis="x", color=grid)
    path_axis.grid(axis="y", color=grid)
    for axis in (gaps_axis, path_axis):
        axis.set_axisbelow(True)
        axis.spines[["top", "left", "right"]].set_visible(False)
        axis.spines["bottom"].set_color("#A6B8C6")
        axis.tick_params(axis="both", colors=navy)

    figure.text(
        0.05,
        0.027,
        "Source: published Databricks analogue release and observed FHFA paths. "
        "Map outlines: Plotly.",
        color=muted,
    )
    figure.savefig(output, dpi=190, facecolor="white")
    plt.close(figure)


def main(argv: Sequence[str] | None = None) -> None:
    """Build one report PNG and optionally save the live case extract for review."""

    parser = argparse.ArgumentParser(description=__doc__.split("\n", 1)[0])
    commands = parser.add_subparsers(dest="figure", required=True)
    coverage = commands.add_parser("forecast-coverage")
    coverage.add_argument("--output", type=Path, required=True)
    split = commands.add_parser("forecast-split")
    split.add_argument("--output", type=Path, required=True)
    kent = commands.add_parser("kent-case")
    kent.add_argument("--output", type=Path, required=True)
    kent.add_argument("--case-input", type=Path, help="Rebuild from a previously exported case")
    kent.add_argument("--save-case", type=Path, help="Save the validated case data as JSON")
    kent.add_argument("--map-input", type=Path, help="Use a local copy of Plotly usa_110m.json")
    args = parser.parse_args(argv)
    args.output.parent.mkdir(parents=True, exist_ok=True)

    if args.figure == "forecast-coverage":
        save_coverage(args.output)
    elif args.figure == "forecast-split":
        save_forecast_split(args.output)
    else:
        case = (
            json.loads(args.case_input.read_text(encoding="utf-8"))
            if args.case_input
            else fetch_kent_case()
        )
        save_kent_case(case, args.map_input, args.output)
        if args.save_case:
            args.save_case.parent.mkdir(parents=True, exist_ok=True)
            args.save_case.write_text(
                json.dumps(case, indent=2, allow_nan=False) + "\n", encoding="utf-8"
            )
    print(f"Wrote {args.output}")


if __name__ == "__main__":
    main()
