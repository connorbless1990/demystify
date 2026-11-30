# Order System

Multi-part order processing service:
- `src/entry/` — HTTP entry points (health check and order intake)
- `src/core/` — Pricing and idempotency engine
- `src/workers/` — Background fulfillment dispatcher
- `src/storage/` — Append-only order ledger
