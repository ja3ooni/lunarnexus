from fastapi import APIRouter, HTTPException

from app.models import JobCreate, JobResponse, JobStatus
from app.services.router import JobRouter

router = APIRouter(prefix="/jobs", tags=["jobs"])
job_router = JobRouter()


@router.post("", response_model=JobResponse)
async def create_job(payload: JobCreate) -> JobResponse:
    job_id = await job_router.submit(payload)
    return JobResponse(job_id=job_id, state=job_router.get_status(job_id))


@router.get("/{job_id}", response_model=JobStatus)
async def get_job(job_id: str) -> JobStatus:
    state = job_router.get_status(job_id)
    if state == "not_found":
        raise HTTPException(status_code=404, detail="Job not found")
    return JobStatus(job_id=job_id, state=state)


@router.post("/{job_id}/cancel", response_model=JobStatus)
async def cancel_job(job_id: str) -> JobStatus:
    state = job_router.cancel(job_id)
    if state == "not_found":
        raise HTTPException(status_code=404, detail="Job not found")
    return JobStatus(job_id=job_id, state=state)
