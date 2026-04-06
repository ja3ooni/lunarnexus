# Deployment Runbook (Portainer + Docker Compose)

## Day 1 Bootstrap

```bash
cp .env.example .env
docker compose up -d --build
```

## Portainer Stack Deploy

1. Create new stack in Portainer.
2. Paste `docker-compose.yml`.
3. Upload `.env` values as environment variables/secrets.
4. Deploy and verify service health.

## Health Checks

```bash
curl -fsS http://localhost:8000/health
curl -fsS http://localhost:9090/-/healthy
curl -fsS http://localhost:3001/api/health
```

## Stripe Webhook

```bash
stripe listen --forward-to https://<domain>/stripe/webhook
```

## Rollback

```bash
docker compose down
docker compose pull
docker compose up -d
```

## Security Checklist

- Use strong Grafana and n8n credentials.
- Rotate provider and Stripe keys.
- Restrict inbound ports with firewall.
- Put API/web behind TLS reverse proxy.
