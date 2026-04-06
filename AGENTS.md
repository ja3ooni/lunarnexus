# AGENTS

## Purpose

This repository contains the NexusAI Compute MVP. Agents should preserve branding, reliability, and low-memory deployment safety.

## Rules of Engagement

1. Never expose underlying GPU provider names in user-facing API or UI.
2. Keep total container memory under 6 GB unless explicitly approved.
3. Prefer additive, test-backed changes with clear docs updates.
4. Keep Stripe webhook verification strict and fail-closed.
5. Add metrics for any new API route or background workflow.

## Engineering Workflow

- Branch naming: `feat/*`, `fix/*`, `chore/*`.
- Every change should include:
  - code
  - test or test rationale
  - ops impact notes
- Update docs in `docs/` when behavior changes.

## Day-by-Day Commands

- Day 1 bootstrap:
  - `cp .env.example .env`
  - `docker compose up -d --build`
- Day 2 API checks:
  - `curl -X POST localhost:8000/jobs -H 'content-type: application/json' -d '{...}'`
- Day 3 SkyPilot dry run:
  - `docker compose run --rm api python -m app.scripts.sky_smoke`
- Day 4 UI check:
  - open `http://localhost:3000`
- Day 5 Stripe local:
  - `stripe listen --forward-to localhost:8000/stripe/webhook`
- Day 6 observability:
  - open `http://localhost:9090` and `http://localhost:3001`
- Day 7 release:
  - run `make test` and `docker stats --no-stream`

## Incident Triage

1. Confirm service health endpoints.
2. Check queue depth and failure metrics.
3. Pause new job submissions if retries spike.
4. Rollback to previous stable compose image tags.

## Improvement Backlog

- Add user auth and team tenancy.
- Add quota controls and per-team limits.
- Add enterprise billing and invoice exports.
- Add autoscaling and spot/on-demand policy tuning.
