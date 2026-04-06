# Testing Guide

## Unit tests

```bash
docker compose run --rm api pytest -q
```

## Integration tests

```bash
docker compose up -d --build api redis
curl -fsS http://localhost:8000/health
curl -fsS -X POST http://localhost:8000/jobs \
  -H "content-type: application/json" \
  -d '{"job_type":"infer","image":"python:3.11","command":"python -c \"print(1)\""}'
```

## E2E tests

1. Start full stack: `docker compose up -d --build`
2. Open `http://localhost:3000`
3. Submit job from homepage
4. Verify job status in `/jobs` page
5. Trigger Stripe webhook using Stripe CLI

## Resource verification (<6 GB)

```bash
docker stats --no-stream
```

Check total memory usage for running containers remains under budget.
