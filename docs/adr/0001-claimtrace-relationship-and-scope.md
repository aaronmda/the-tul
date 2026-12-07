# ADR 0001: Relationship to ClaimTrace and Project Scope Boundaries

**Status:** Accepted  
**Date:** 2026-05-27  
**Deciders:** Project owner (user), Grok (implementer)

## Context

The Túl was conceived as "Ancestry for Narratives" — focused on temporal origin tracing (earliest public appearances) and later monitoring/alerting for narratives and claims as they spread.

During initial research, we discovered **ClaimTrace** (github.com/machinesoul11/ClaimTrace by R.J. Finnegan), a brand-new, solo, high-quality open-source project with extremely aligned principles:
- Evidence-first capture with hashes, timestamps, and preservation
- Strict separation of sources, evidence, claims, and conclusions
- Neutral language discipline (no fraud/legal verdicts)
- Local-first architecture
- Plugin-friendly design

ClaimTrace's current focus is deep per-claim auditing and incentive/funnel signal detection for creator/organization claims. It is not (yet) oriented toward broad web-scale origin tracing across archives, variant lineage over time, or ongoing monitoring + alerts.

The user explicitly wanted to understand ClaimTrace before deciding whether to build on top of it, fork it, or treat it as related work.

## Decision

We will treat **The Túl and ClaimTrace as sibling / companion projects** rather than merging or forking at this stage.

Specifics:
- The Túl will **not** block its development waiting for ClaimTrace maturity or maintainer coordination.
- We will design The Túl's core provenance and sighting records so they are **easily exportable** or mappable into ClaimTrace's `source` + `evidence_item` model.
- We will prioritize making The Túl excellent at the things ClaimTrace currently does less of: broad temporal "first appearance" search using Wayback + other archives, variant tracking, and (later) monitoring/alerting.
- Once The Túl has a working Phase 1 tracer, we will evaluate offering a clean exporter or even a "temporal-origin" plugin back to ClaimTrace.
- Long-term goal: Users who want both deep audit trails (ClaimTrace) + fast ancestry + watches (The Túl) can use both tools together with minimal friction.

## Rationale

- ClaimTrace has very strong, thoughtful foundations and ethical guardrails that match The Túl's values. Duplicating that work would be wasteful.
- The two tools have meaningfully different primary axes:
  - ClaimTrace: "How well is this claim supported by preserved evidence, and what incentive signals exist?"
  - The Túl: "When and where did versions of this narrative first appear publicly, and how is it spreading now?"
- ClaimTrace is a very new solo project (as of May 2026). Tying The Túl's fate to its roadmap and availability carries risk.
- Building a focused, high-quality origin + monitoring tool and making it interoperable is more valuable to the ecosystem than trying to be everything in one codebase.

## Consequences

**Positive:**
- Faster progress on the specific "first appearance + narrative lineage" feature the original request emphasized.
- Avoids scope bloat.
- Creates potential for healthy collaboration later.
- Respects the user's desire not to duplicate existing good work unnecessarily.

**Negative / Risks:**
- Some duplication of capture/preservation logic in the short term.
- Users may need to run two tools for the full experience initially.
- We must invest in good export/import or shared schema work (this will be tracked as a Phase 1+ deliverable).

## Alternatives Considered

1. **Fork ClaimTrace and extend it** — Rejected. Would dilute ClaimTrace's clear audit focus and create maintenance burden on a brand-new project whose maintainer may have different priorities.
2. **Build The Túl strictly as a set of plugins inside ClaimTrace** — Rejected for now. ClaimTrace's plugin model is still maturing, and the monitoring/alerting vision is quite different from its current design center.
3. **Ignore ClaimTrace entirely** — Rejected. Too much philosophical and technical overlap; would be poor stewardship of the open source space.

## Follow-up Actions

- [ ] Design minimal "ProvenanceSighting" / "NarrativeEvent" record shapes in The Túl that are mappable to ClaimTrace.
- [ ] After Phase 1 tracer is working, create a clean JSON exporter compatible with ClaimTrace's source/evidence model.
- [ ] Reach out to R.J. Finnegan (machinesoul11) with a summary of The Túl + offer to collaborate on interoperability once we have something concrete to show.
- [ ] Revisit this decision after 3-6 months of progress or if ClaimTrace evolves significantly.

## References

- ClaimTrace repo: https://github.com/machinesoul11/ClaimTrace
- ClaimTrace PROTOCOL.md and architecture docs (reviewed May 2026)
- Original user conversation (May 2026)
