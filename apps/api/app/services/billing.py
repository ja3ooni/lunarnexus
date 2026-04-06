from dataclasses import dataclass


@dataclass
class UsageRecord:
    job_id: str
    seconds: int
    unit_amount_cents: int


class BillingService:
    def __init__(self) -> None:
        self.records: list[UsageRecord] = []

    def record_usage(self, job_id: str, seconds: int, unit_amount_cents: int) -> UsageRecord:
        rec = UsageRecord(job_id=job_id, seconds=seconds, unit_amount_cents=unit_amount_cents)
        self.records.append(rec)
        return rec
