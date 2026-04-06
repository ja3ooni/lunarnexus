from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import PlainTextResponse
from prometheus_client import CONTENT_TYPE_LATEST, Counter, Histogram, generate_latest

from app.routes.jobs import router as jobs_router
from app.routes.stripe_webhooks import router as stripe_router

app = FastAPI(title="NexusAI Compute API", version="0.1.0")
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

REQUEST_COUNT = Counter("nexusai_http_requests_total", "Total HTTP requests", ["path", "method"])
REQUEST_LATENCY = Histogram("nexusai_http_request_seconds", "Request latency", ["path", "method"])


@app.middleware("http")
async def metrics_middleware(request, call_next):
    route = request.scope.get("route")
    path = getattr(route, "path", request.url.path)
    method = request.method
    REQUEST_COUNT.labels(path=path, method=method).inc()
    with REQUEST_LATENCY.labels(path=path, method=method).time():
        return await call_next(request)


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "service": "nexusai-api"}


@app.get("/metrics")
def metrics() -> PlainTextResponse:
    return PlainTextResponse(generate_latest().decode("utf-8"), media_type=CONTENT_TYPE_LATEST)


app.include_router(jobs_router)
app.include_router(stripe_router)
