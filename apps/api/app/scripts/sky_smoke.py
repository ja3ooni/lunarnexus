import asyncio

from app.models import JobCreate, JobType
from app.services.router import JobRouter


async def main() -> None:
    router = JobRouter()
    job_id = await router.submit(
        JobCreate(job_type=JobType.infer, image="python:3.11", command="python -c 'print(1)'")
    )
    print({"job_id": job_id, "state": router.get_status(job_id)})


if __name__ == "__main__":
    asyncio.run(main())
