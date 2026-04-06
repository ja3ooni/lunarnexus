from abc import ABC, abstractmethod
from dataclasses import dataclass

from app.models import JobCreate


@dataclass
class ProviderResult:
    provider_job_id: str
    state: str
    internal_provider_name: str


class ProviderAdapter(ABC):
    @abstractmethod
    async def submit_job(self, job: JobCreate) -> ProviderResult: ...

    @abstractmethod
    async def get_status(self, provider_job_id: str) -> ProviderResult: ...

    @abstractmethod
    async def cancel_job(self, provider_job_id: str) -> ProviderResult: ...

    @abstractmethod
    async def estimate_cost(self, job: JobCreate) -> float: ...
