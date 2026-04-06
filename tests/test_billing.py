from app.services.billing import BillingService


def test_record_usage():
    svc = BillingService()
    rec = svc.record_usage(job_id="job_1", seconds=120, unit_amount_cents=200)
    assert rec.job_id == "job_1"
    assert rec.seconds == 120
