#!/usr/bin/env bash
set -euo pipefail

if ! command -v stripe >/dev/null 2>&1; then
  echo "Stripe CLI is required: https://stripe.com/docs/stripe-cli"
  exit 1
fi

echo "Forwarding Stripe events to local API webhook..."
stripe listen --forward-to localhost:8000/stripe/webhook
