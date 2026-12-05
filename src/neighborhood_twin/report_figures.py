"""Render the forecast interval figure from the finalized evaluation rows.

AI Assistance:
OpenAI ChatGPT was used for code debugging, code generation, code/repo organization,
and code methodological brainstorming. All final modeling, implementation,
validation, commentary, and interpretation were performed and verified by the authors.
Model used: GPT-6
"""

from __future__ import annotations

from collections.abc import Mapping, Sequence
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from matplotlib.figure import Figure

COVERAGE_NOTE = (
    "Source: model-specific split-conformal intervals calibrated on reserved origins and "
    "evaluated on later outcomes."
)
MODEL_LABELS = {
    "regularized_linear": "Regularized linear",
    "gradient_boosted_trees": "Gradient-boosted trees",
}


def forecast_interval_figure(rows: Sequence[Mapping[str, object]]) -> Figure:
    """Draw later-period coverage for both supervised models at both horizons.

    Rows must belong to one finalization run. The reference lines use the target
    and minimum coverage stored in those rows. Hatching reflects the combined
    evaluation check, which also includes point accuracy and observation count.
    """

    from matplotlib import pyplot as plt

    keys = [(model, horizon) for horizon in (1, 3) for model in MODEL_LABELS]
    by_key = {(str(row["model_name"]), int(str(row["horizon_years"]))): row for row in rows}
    if len(rows) != len(keys) or set(by_key) != set(keys):
        raise ValueError(
            "Interval coverage requires one row for each supervised model and horizon."
        )
    run_ids = {row["forecast_final_run_id"] for row in rows}
    if len(run_ids) != 1 or not all(run_ids):
        raise ValueError("Interval coverage requires rows from one finalized forecast run.")
    references = {
        (float(str(row["nominal_coverage"])), float(str(row["minimum_required_interval_coverage"])))
        for row in rows
    }
    if len(references) != 1:
        raise ValueError("Interval coverage requires a shared target and minimum coverage.")
    target, floor = references.pop()
    coverage = [float(str(by_key[key]["empirical_interval_coverage"])) for key in keys]
    if not (0 <= floor <= target <= 1 and all(0 <= rate <= 1 for rate in coverage)):
        raise ValueError("Interval coverage rates must be between zero and one.")
    passed = [by_key[key]["meets_evaluation_thresholds"] for key in keys]
    if not all(isinstance(value, bool) for value in passed):
        raise ValueError("Interval coverage requires boolean evaluation check results.")

    navy, blue, teal = "#17324D", "#3776AB", "#2A9D8F"
    muted, grid = "#5F6B76", "#D8DEE4"
    percentages = [rate * 100 for rate in coverage]
    with plt.rc_context({"font.size": 10, "font.family": "DejaVu Sans"}):
        figure, axis = plt.subplots(figsize=(11.5, 6.4), facecolor="white")
        bars = axis.bar(range(len(keys)), percentages, width=0.58, color=[blue, teal] * 2, zorder=2)
        for bar, meets_threshold in zip(bars, passed, strict=True):
            if not meets_threshold:
                bar.set_hatch("//")
        axis.bar_label(bars, fmt="%.1f%%", padding=5, color=navy)
        axis.axhline(
            target * 100,
            color=navy,
            linewidth=1.5,
            linestyle="--",
            label=f"Target coverage ({target:.0%})",
            zorder=1,
        )
        axis.axhline(
            floor * 100,
            color="#E9A23B",
            linewidth=1.5,
            linestyle=":",
            label=f"Coverage floor ({floor:.0%})",
            zorder=1,
        )
        axis.set_xticks(
            range(len(keys)),
            [f"{horizon}-year\n{MODEL_LABELS[model]}" for model, horizon in keys],
        )
        axis.set_ylim(0, 108)
        axis.set_yticks(range(0, 101, 20))
        axis.set_ylabel("Observed coverage (%)", color=navy)
        axis.tick_params(colors=navy)
        axis.grid(axis="y", color=grid, linewidth=0.8)
        axis.set_axisbelow(True)
        for spine in axis.spines.values():
            spine.set_color(grid)

        figure.suptitle(
            "How often did forecast ranges contain the outcome?",
            x=0.10,
            y=0.955,
            ha="left",
            fontsize=17,
            color=navy,
        )
        figure.text(
            0.10,
            0.885,
            "Hatching marks a result that missed at least one evaluation check.",
            fontsize=11,
            color=muted,
        )
        figure.legend(
            loc="upper left",
            bbox_to_anchor=(0.10, 0.85),
            ncols=2,
            frameon=False,
            borderaxespad=0,
            labelcolor=navy,
        )
        figure.text(0.02, 0.02, COVERAGE_NOTE, fontsize=8.2, color=muted)
        figure.subplots_adjust(left=0.10, right=0.98, bottom=0.19, top=0.76)
    return figure
