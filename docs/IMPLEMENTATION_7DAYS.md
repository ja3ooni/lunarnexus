# NEXUSAI COMPUTE MVP — CURSOR/CODEX 7-DAY IMPLEMENTATION

## Day 1 Commands

```bash
cp .env.example .env
docker compose up -d --build
docker compose ps
```

## Day 2 Commands (FastAPI)

```bash
curl -fsS http://localhost:8000/health
curl -X POST localhost:8000/jobs \
  -H "content-type: application/json" \
  -d '{"job_type":"train","image":"python:3.11","command":"python train.py"}'
```

## Day 3 Commands (SkyPilot)

```bash
docker compose run --rm api python -m app.scripts.sky_smoke
```

## Day 4 Commands (Next.js)

```bash
open http://localhost:3000
open http://localhost:3000/jobs
```

## Day 5 Commands (Stripe + n8n)

```bash
bash scripts/stripe_test_events.sh
ls n8n/workflows
```

## Day 6 Commands (Observability)

```bash
curl -fsS http://localhost:8000/metrics | head
open http://localhost:9090
open http://localhost:3001
```

## Day 7 Commands (Test + Release)

```bash
docker compose run --rm api pytest -q
docker stats --no-stream
```
