import stripe
from fastapi import APIRouter, Header, HTTPException, Request

from app.config import settings
from app.services.billing import BillingService

router = APIRouter(prefix="/stripe", tags=["stripe"])
billing = BillingService()


@router.post("/webhook")
async def stripe_webhook(
    request: Request,
    stripe_signature: str = Header(default="", alias="Stripe-Signature"),
) -> dict:
    if not settings.stripe_secret_key or not settings.stripe_webhook_secret:
        raise HTTPException(status_code=503, detail="billing webhook not configured")
    payload = await request.body()
    stripe.api_key = settings.stripe_secret_key
    try:
        event = stripe.Webhook.construct_event(
            payload=payload,
            sig_header=stripe_signature,
            secret=settings.stripe_webhook_secret,
        )
    except Exception as exc:  # noqa: BLE001
        raise HTTPException(status_code=400, detail="invalid webhook") from exc

    if event["type"] == "checkout.session.completed":
        session = event["data"]["object"]
        billing.record_usage(
            job_id=session.get("client_reference_id", "unknown"),
            seconds=60,
            unit_amount_cents=100,
        )
    return {"received": True}
