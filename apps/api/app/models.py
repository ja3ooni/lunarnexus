from enum import Enum
from typing import Any

from pydantic import BaseModel, Field


class JobType(str, Enum):
    train = "train"
    infer = "infer"


class JobCreate(BaseModel):
    job_type: JobType
    image: str
    command: str
    gpu_count: int = Field(default=1, ge=1, le=8)
    priority: int = Field(default=5, ge=1, le=10)
    metadata: dict[str, Any] = Field(default_factory=dict)


class JobStatus(BaseModel):
    job_id: str
    state: str
    message: str = ""


class JobResponse(BaseModel):
    job_id: str
    state: str
    display_provider: str = "NexusAI Managed Compute"
