SHELL := /bin/bash

.PHONY: setup up down logs test lint smoke

setup:
	cp -n .env.example .env || true

up:
	@test -f .env || (echo "Missing .env. Run: cp .env.example .env"; exit 1)
	docker compose up -d --build

down:
	docker compose down

logs:
	docker compose logs -f --tail=200

test:
	docker compose run --rm api pytest -q

lint:
	docker compose run --rm api ruff check .

smoke:
	curl -fsS http://localhost:8000/health && echo
	curl -fsS http://localhost:8000/metrics | head -n 5
