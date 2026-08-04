# Personasmith / Soulwright

> **Service:** Agent · **User sees:** Agents · **Repo:** Personasmith · **Status:** v3 built as prompts
> **Personasmith** is the generator; **Soulwright** is the file format it emits. Homeslice is *not*
> part of the product — see the note at the foot of this page and the [Component Register](README.md).

**Role in system:** the persona factory — how "custom agents tuned to the business AND the person they're helping" actually get made.

- **Inference density theory:** conviction-first prompts exploit KV-cache prefill to shape decode — personas are engineered, not written
- **Personasmith v3:** conviction-first expert personas with drift recovery, probe handling, SPEC CARD delivery; GOVERNED mode generates personas that know their calibration limits and can request other experts
- **Soulwright:** matched SOUL.md + AGENTS.md pairs for Hermes Agent instances
- In the harness retainer: gap analysis says *which* agent a person needs; the Authority Baseline says what it may touch; Personasmith makes it *good at the job and matched to the human*

**Consumes:** task definitions, business context from the brain, person context. **Produces:** persona/agent definitions consumed by manifests.

---

## Not part of the product: Homeslice

Matt's own Hermes instance (Hetzner, Telegram) with a five-persona roster. It is the personal
proof that the conviction-first pattern holds in daily use, and it is worth keeping as evidence —
but no client ever touches it and nobody needs to build it. It is not a service, and it does not
appear in the [Component Register](README.md).
