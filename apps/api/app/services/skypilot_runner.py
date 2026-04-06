import uuid

from app.models import JobCreate


class SkyPilotRunner:
    """Thin wrapper around SkyPilot command generation.

    In production, this should invoke `sky launch` and parse machine-readable output.
    For MVP, this returns deterministic IDs and emulates successful dispatch.
    """

    async def launch(self, job: JobCreate, provider_hint: str) -> str:
        _ = (job, provider_hint)
        return f"sky-{uuid.uuid4().hex[:12]}"
