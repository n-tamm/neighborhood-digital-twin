# Databricks notebook source
# AI Assistance:
# OpenAI ChatGPT was used for code debugging, code generation, code/repo organization,
# and code methodological brainstorming. All final modeling, implementation,
# validation, commentary, and interpretation were performed and verified by the authors.
# Model used: GPT-6
# ruff: noqa: F821

from datetime import UTC, datetime

from databricks.sdk import WorkspaceClient
from databricks.sdk.service.apps import ApplicationState, ComputeState
from databricks.sdk.service.jobs import JobSettings, PauseStatus


def pause_schedule(workspace: WorkspaceClient, job_id: int) -> None:
    """Pause this job's schedule at expiry while preserving timing and job settings."""
    settings = workspace.jobs.get(job_id).settings
    if settings is None or settings.schedule is None:
        raise RuntimeError(f"Job {job_id} does not have a schedule to pause.")
    schedule = settings.schedule
    if schedule.pause_status != PauseStatus.PAUSED:
        schedule.pause_status = PauseStatus.PAUSED
        workspace.jobs.update(job_id, new_settings=JobSettings(schedule=schedule))
    print(f"Hourly app check has expired. Schedule for job {job_id} is paused.")


def check_app(workspace: WorkspaceClient, app_name: str) -> None:
    """Start stopped compute or report the existing state without interrupting the app."""
    app = workspace.apps.get(app_name)
    compute = app.compute_status
    runtime = app.app_status
    state = compute.state if compute else None
    if state == ComputeState.STOPPED:
        if app.active_deployment is None:
            raise RuntimeError(f"{app_name} has no active deployment to start.")
        workspace.apps.start(app_name)
        print(f"Requested start for the existing deployment of {app_name}.")
    elif state in {ComputeState.STARTING, ComputeState.STOPPING, ComputeState.UPDATING}:
        print(f"{app_name} compute is {state.value}. The next check will read its status.")
    elif state == ComputeState.ACTIVE and runtime and runtime.state == ApplicationState.RUNNING:
        print(f"{app_name} is running.")
    else:
        raise RuntimeError(f"{app_name} needs inspection: compute={compute}, app={runtime}")


dbutils.widgets.text("app_name", "neighborhood-intelligence")
dbutils.widgets.text("job_id", "")
dbutils.widgets.text("expires_at_utc", "")

expires_at = datetime.fromisoformat(dbutils.widgets.get("expires_at_utc"))
if expires_at.utcoffset() is None:
    raise ValueError("expires_at_utc must include a time zone.")

workspace = WorkspaceClient()
if datetime.now(UTC) >= expires_at:
    pause_schedule(workspace, int(dbutils.widgets.get("job_id")))
else:
    check_app(workspace, dbutils.widgets.get("app_name"))
