import uuid

from app.models import JobCreate
from app.services.skypilot_runner import SkyPilotRunner


class JobRouter:
    def __init__(self) -> None:
        self.runner = SkyPilotRunner()
        self.jobs: dict[str, dict] = {}

    def _provider_order(self, job: JobCreate) -> list[str]:
        # Strict fallback order for MVP.
        if job.job_type.value == "infer":
            return ["runpod", "lambda", "vast"]
        return ["vast", "runpod", "lambda"]

    async def submit(self, job: JobCreate) -> str:
        job_id = f"job_{uuid.uuid4().hex[:10]}"
        last_error = None
        for provider in self._provider_order(job):
            try:
                provider_job_id = await self.runner.launch(job, provider)
                self.jobs[job_id] = {
                    "state": "running",
                    "provider_job_id": provider_job_id,
                    "provider": provider,  # Internal only; never return this in DTO.
                }
                return job_id
            except Exception as exc:  # noqa: BLE001
                last_error = str(exc)
        self.jobs[job_id] = {"state": "failed", "message": last_error or "provider dispatch failed"}
        return job_id

    def get_status(self, job_id: str) -> str:
        return self.jobs.get(job_id, {}).get("state", "not_found")

    def cancel(self, job_id: str) -> str:
        if job_id not in self.jobs:
            return "not_found"
        self.jobs[job_id]["state"] = "canceled"
        return "canceled"
