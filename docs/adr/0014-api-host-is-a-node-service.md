# ADR-0014 — The API host is a small Node service, not Edge Functions

**Status:** accepted · 2026-08-07
**Context:** Phase 2 slice 3. The 8-endpoint API surface ([data-model spec §5](../specs/backend-data-model.md))
needs a host. Candidates: Supabase Edge Functions (Deno) vs. a small Node HTTP service.

**Decision:** one Node service (`apps/api` in advisor-os), built on Hono + `@hono/node-server`,
deployable to any Node host (hosting picked in the deployment slice; runs locally today).

**Reasons:**

1. **The codebase is Node.** The ledger, notary, and compiler use `node:crypto` (Ed25519,
   sha256); the whole workspace is Node 22 + npm + vitest + tsx. Edge Functions are Deno —
   every package would gain a compatibility risk for zero product benefit.
2. **The JWT-minting requirement.** Slice 2 proved `core.assert()` accepts writes only with a
   workspace-scoped JWT (tenancy enforced by the SQL). The API host must mint short-lived,
   workspace-scoped tokens per request (HS256 with the project JWT secret, held server-side).
   That's ordinary server code; it wants one process we fully control.
3. **Inngest mounts in the same process.** The research pipeline's durable functions are
   served by the Inngest SDK's HTTP handler — mounting it on the same Hono app gives one
   deployable unit for API + pipelines.
4. **Tenant-resident posture** (runtime spec §3): the eventual worker/gateway runs in the
   client's environment. A plain Node service is portable to that posture; Edge Functions
   are not.

**Consequences:** two new justified dependencies in `apps/api` (`hono` + `@hono/node-server`
— tiny, standard, framework-free routing; `jose` — correct JWT signing beats hand-rolling
crypto encoding). Deployment target (Fly/Railway/Render/VM) is deliberately deferred; nothing
in the service may assume a particular host.
