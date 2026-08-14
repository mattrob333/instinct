# Liveframeworks

> **Services:** Framework *and* Strategist (prototype) · **User sees:** Frameworks (inside Company Model), the Strategist's instruments · **Repo:** [Liveframeworks](https://github.com/mattrob333/Liveframeworks) (branch `dev/first-run`) · **Status:** built and running — standalone
> The working implementation of the Compiler essay's whole board: the fifteen-framework stack
> plus RACI, running as sixteen connected agents. See the [Component Register](README.md).

**Role in system:** the framework runtime that already runs — the layer the essay's status table
called "PRO candidates — harness built, manifests unwritten." The manifests are written here.

- **Sixteen framework agents** with engineered voices (the Cartographer, the Surveyor, the
  Conductor, the Dispatcher…), each a codified analytical workflow: reads evidence + upstream
  artifacts, writes a structured artifact (typed payload + evidence refs) plus a human rendering
- **The dependency graph is data** (`lib/frameworks.js`): `feeds` / `SOURCES` encode which
  frameworks wake which; `deriveActiveAgents` is the single readiness rule; "wakes N" is computed
  by simulating completion — the scheduling mechanics the Workspace framework surface needs
- **Staleness propagation** (`markDependentArtifactsStale`): any upstream evidence change marks
  dependent artifacts stale rather than silently wrong — the same mechanic the Pulse runs at
  event scale, already solved at click scale
- **First-run product** (its PRODUCT.md): URL + one paragraph auto-draws the BMC; chat argues
  with the map, never gates it; light-paper brief surface built for screensharing; the printed
  client brief + agent-readable markdown export
- **Alignment to canon:** artifacts = Framework Runs (dual-output, matching Super BMC's
  artifact+variables architecture); `status: stale` = Memory's staleness made visible; the ToC
  agent = the constraint queue's computed half; the per-agent chat rail = the Strategist playing
  one instrument

## The three harvests

1. **Dependency graph + scheduling mechanics** (`lib/frameworks.js`, `lib/nextSteps.js`,
   `deriveActiveAgents`) → Framework service: readiness, wakes-count recommendation, next-step
   guidance for the Workspace framework surface.
2. **Run harness + artifact model** (structured payload, evidence refs, staleness, partial
   re-runs) → Framework Runs writing typed variables + fact records into Model/Memory instead of
   `lf:*` localStorage.
3. **The sixteen agent voices and prompts** → the first sixteen Framework Run manifests on the
   pipelines-spec harness.

## What does NOT harvest

- The BYO-key/localStorage posture — the workspace runs on the backend's single write path
- Amber as identity accent — re-grade on harvest; **amber is reserved for the constraint**
- The visible sixteen-agent roster — personas surface as artifact bylines under the one
  Strategist, never as a cast the client must navigate (its own PRODUCT.md already hides the
  roster on first-run; keep that instinct at Instinct scale)

**Consumes:** intake buckets today (business URL + description, leadership interviews, call
transcripts, org chart) — the captured Company Model after conversion ([ADR-0016](../adr/0016-engagement-seeds-the-framework-stack.md)).
**Produces:** framework artifacts + evidence, the constraint reading, the client brief.

**Standing exception:** stays live and un-archived after harvest as the public PRO-tier
demonstration — the clickable companion to
[The Compiler Arrives](../essays/the-compiler-arrives.md) and the waitlist's front door.
