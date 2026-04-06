# NexusAI Compute RAM Budget

Target host memory budget for containers: **< 6 GB**

| Service | Limit | Notes |
|---|---:|---|
| `web` (Next.js) | 700 MB | Production mode, minimal node heap |
| `api` (FastAPI + uvicorn) | 700 MB | 1 worker default for CX32 |
| `redis` | 256 MB | Queue + short-lived cache |
| `n8n` | 512 MB | Cron + webhook automation |
| `prometheus` | 512 MB | 7-day retention |
| `grafana` | 512 MB | Lightweight dashboards |
| `node-exporter` | 128 MB | host metrics |
| `cadvisor` | 128 MB | container metrics |
| **Total** | **3448 MB** | leaves >2 GB headroom |

## Enforcement

- Docker Compose memory limits for every service.
- Prometheus retention tuned for memory efficiency.
- No heavyweight database for MVP; use Redis + in-memory metadata.
- Keep FastAPI worker count low and horizontal scale later.

## Validation Commands

```bash
docker compose ps
docker stats --no-stream
curl -fsS http://localhost:8000/health
curl -fsS http://localhost:9090/-/healthy
```
