# ADR 0002: Storage Tiers, Capture Levels, and Disk Management Strategy

**Status:** Accepted  
**Date:** 2026-05-27  
**Deciders:** Project owner (user), Grok (implementer)

## Context

During initial project setup the user asked directly: "how much drive space will this require? any estimate?"

The nature of The Túl (deep archive-backed tracing + long-term monitoring of narratives) means it can generate significant data:
- Raw HTML from captures
- Screenshots via Playwright
- Excerpts, hashes, metadata
- Historical observation logs for watched items (the "camelcamelcamel for narratives" requirement)

Without deliberate design, a user running aggressive monitoring could easily accumulate 10–50+ GB over time, especially if full page captures + screenshots are stored for every sighting.

We need a strategy that:
- Makes disk usage transparent and controllable from day one.
- Supports the full range of use cases (casual investigation → serious long-term monitoring).
- Prevents unpleasant surprises.

## Decision

The Túl will implement **explicit capture levels** and **storage accounting + controls** as a core architectural feature, not an afterthought.

### Capture Levels (applied per trace or per watch)

| Level | Name                  | What is stored                                      | Typical size per item | Default for |
|-------|-----------------------|-----------------------------------------------------|-----------------------|-------------|
| 0     | Metadata Only         | URL, timestamp, hash, title, excerpt, archive links, basic metadata | < 5–20 KB            | Watches (baseline) |
| 1     | Text + Evidence       | Level 0 + full extracted text / HTML (sanitized) + verification proof | 50–800 KB            | One-shot traces (default) |
| 2     | Full Artifact         | Level 1 + screenshot (PNG/WebP) + any media extracted | +200 KB – 2 MB       | High-priority watches or explicit user request |

Users can set a **global default** and **per-watch overrides**.

### Key Policies

1. **Storage Accounting** must be visible at all times:
   - `the-tul storage status` command shows breakdown (by watch, by level, total).
   - Web/CLI dashboard (later) shows a storage gauge.

2. **Pruning & Lifecycle**:
   - Configurable retention periods per level (e.g. "downgrade Level 2 to Level 0 after 180 days").
   - Easy "purge raw artifacts older than X for these watches".
   - Emergency "aggressive cleanup" mode that keeps only Level 0 + essential metadata.

3. **One-shot traces vs Persistent Watches**:
   - Manual `trace` commands default to Level 1 (good reports without bloat).
   - New watches default to Level 0 (cheap to run many).
   - User can "upgrade" any past sighting or watch.

4. **External / Cold Storage** (Phase 2+):
   - Option to offload Level 2 artifacts to S3-compatible storage, local NAS, or external drive while keeping searchable metadata locally.

5. **Local LLM / Embedding models** are treated as separate from user data and clearly labeled (they can be 4–8 GB and are optional).

## Rationale

- Directly answers the user's space question with transparency instead of vague promises.
- Enables the ambitious monitoring vision without making the tool dangerous to run on normal hardware.
- Matches the "user in control" principle from the Vision.
- Prevents the common failure mode of archival tools where disk usage becomes a silent killer of the project.

## Consequences

**Positive:**
- Users can safely experiment with many watches.
- Power users doing serious work can turn the dials up intentionally.
- Storage becomes a first-class, auditable part of the system (aligns with the evidence/timestamp ethos).

**Trade-offs:**
- Slightly more complex data model and UI (worth it).
- We must implement storage tracking and pruning relatively early (before Phase 2 monitoring).
- Some engineering effort in the first working slices.

## Implementation Notes

- Storage tracking will be implemented in the core data layer from the first working prototype.
- The `TraceResult` and `Sighting` models will always carry a `capture_level` field.
- Pruning logic will be a dedicated service (not an afterthought script).
- We will surface storage cost estimates when a user creates or upgrades a watch ("This watch at Level 2 is projected to use ~X GB/year at current activity").

## Alternatives Considered

- "Store everything at max fidelity and let the user figure it out later" — Rejected. Violates user control and risks the entire project being abandoned when drives fill up.
- "Only support Level 0 + external links" — Rejected. Many users will want local copies for reliability and offline review.
- Ignore the problem until Phase 2 — Rejected. The user already asked the question in Phase 0.

## Follow-up Actions

- [ ] Define `CaptureLevel` enum and attach it to all sighting/provenance models.
- [ ] Implement `StorageManager` service with accounting + pruning APIs.
- [ ] Add `the-tul storage` command group in the CLI (status, analyze, prune, export).
- [ ] Include storage projections in watch creation flow.
- [ ] Document realistic annual storage ranges in user guide (light / moderate / heavy scenarios).
- [ ] Revisit cold storage offloading strategy in Phase 2 planning.

## References

- User question about drive space (May 2026 conversation)
- ClaimTrace's approach to raw_html + screenshot object storage (reviewed for inspiration)
- camelcamelcamel-style long-term history tracking requirement
