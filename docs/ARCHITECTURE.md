# NexusAI Compute Architecture

## Day 0 Text Diagram

```text
                    +-----------------------------+
                    |      NexusAI Web (Next.js) |
                    +--------------+--------------+
                                   |
                                   v
                    +-----------------------------+
                    | NexusAI API (FastAPI)       |
                    | - auth/session guard        |
                    | - job submit/status/cancel  |
                    | - billing webhook endpoint  |
                    +------+----------------------+
                           |
               +-----------+-----------+
               |                       |
               v                       v
      +------------------+   +----------------------+
      | Job Queue/Redis  |   | Billing + Metering   |
      +--------+---------+   +----------+-----------+
               |                        |
               v                        v
      +------------------+      +-------------------+
      | Sky Router       |      | Stripe            |
      | cost/sla policy  |      | products/metering |
      +--------+---------+      +-------------------+
               |
               v
      +------------------+      (hidden from user)
      | SkyPilot Runner  |-----> Vast.ai
      | template+dispatch|-----> RunPod
      +------------------+-----> Lambda

  +----------------+     +-----------------+     +----------------+
  | Prometheus     |<----| API / Exporters |---->| Grafana        |
  +----------------+     +-----------------+     +----------------+

                    +-----------------------------+
                    | n8n Automations             |
                    | notifications/retries/daily |
                    +-----------------------------+
```

## Design Decisions

- **Provider abstraction first:** UI and API responses expose only NexusAI job concepts.
- **Policy-driven routing:** Sky router chooses provider by job profile and cost/SLA.
- **Failure tolerance:** provider fallback chain is deterministic and logged.
- **Operational safety:** every service exposes health and metrics endpoints.
- **Portability:** same Compose stack runs locally and in Portainer.

## Branding Guardrail

- Never return provider names from user-facing APIs.
- Never render provider names in frontend views.
- Provider details are only internal metrics/log tags.
