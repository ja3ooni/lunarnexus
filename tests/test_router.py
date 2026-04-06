import pytest

from app.models import JobCreate, JobType
from app.services.router import JobRouter


@pytest.mark.asyncio
async def test_submit_job_returns_running_state():
    router = JobRouter()
    job = JobCreate(job_type=JobType.infer, image="python:3.11", command="echo ok")
    job_id = await router.submit(job)
    assert job_id.startswith("job_")
    assert router.get_status(job_id) == "running"
