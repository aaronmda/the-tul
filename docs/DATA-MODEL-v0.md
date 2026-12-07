# The Túl — Data Model v0 (Narrative Map)

**Status:** Initial draft for discussion and iteration.  
**Primary Test Case:** Q (QAnon / the original Q drops and early ecosystem) — see [docs/examples/01-q-as-first-case-study.md](../examples/01-q-as-first-case-study.md)

**Goal:** Define the minimal but extensible set of entities and relationships needed to support both the bare-minimum mandate and the North Star ambition.

## Design Principles

1. **Graph-native** — The primary way of thinking about the data is as a graph of entities and typed relationships, not documents or timelines.
2. **Observable only** — We only record what can be directly observed or reliably inferred from public data. No mind-reading.
3. **Strong provenance** — Every entity and relationship should be traceable to specific public sources + capture times.
4. **Extensible signals** — "Why" information lives in a flexible Signals layer rather than being hardcoded into core entities.
5. **Cross-platform first** — The model should make it natural to connect activity across YouTube, Reddit, X, web, etc.
6. **Human + machine friendly** — The model should support both algorithmic pattern detection and skilled human exploration.

## Core Entities

### 1. Account
A public identity on a platform.

- `id` (internal)
- `platform` (youtube, reddit, x, web, ...)
- `platform_id` (channel id, username, handle, etc.)
- `display_name`
- `url`
- `first_seen_at`
- `last_seen_at`
- `observed_attributes` (JSON) — follower count at time of capture, account age, verification status, etc.
- `profile_snapshot_refs` (links to stored public profile data)

Relationships:
- Account --[posted]--> Item
- Account --[amplified]--> Item
- Account --[belongs_to]--> Audience (inferred clusters)
- Account --[exhibits]--> BehavioralSignature

### 2. Item
A single public piece of content (post, video, comment, article, etc.).

- `id`
- `platform`
- `platform_id`
- `url`
- `published_at` (when the platform says it was created)
- `captured_at` (when we first observed it)
- `author_account_id`
- `title` / `text` / `media_refs`
- `engagement_snapshot` (views, likes, comments, etc. at capture time)
- `raw_data_ref` (link to stored public version if we have one)
- `content_hash`

Relationships:
- Item --[contains]--> Claim (or is part of Narrative)
- Item --[targets / reaches]--> Audience
- Item --[precedes / mutates_from]--> Item (lineage)

### 3. Narrative (or Claim Cluster)
A semantic grouping of Items that are advancing meaningfully similar ideas over time.

This is one of the hardest and most important entities.

- `id`
- `canonical_description` (human-written or LLM-assisted summary of the core claim)
- `first_observed_at`
- `variants` (different framings of the same underlying idea)
- `status` (emerging, active, dormant, mutated, etc.)

Relationships:
- Narrative --[manifested_in]--> Item
- Narrative --[evolved_from]--> Narrative

### 4. Signal
Observable indicators that help answer "why" this is happening here, now, in this way.

Signals are attached to Accounts, Items, or Narratives.

Examples (extensible):
- Language signals (urgency, emotional valence, specific rhetorical patterns)
- Incentive/funnel signals (links to products, donation pages, specific calls to action)
- Coordination signals (near-simultaneous posting patterns, shared phrasing across accounts, cross-posting structures)
- Audience targeting signals (specific communities being addressed or provoked)
- Behavioral signatures (account age vs activity, posting consistency, network position)

- `id`
- `type`
- `strength` (weak/medium/strong or numeric)
- `evidence_refs` (which Items/Accounts support this signal)
- `detected_at`
- `detector_version`

### 5. Audience / Community
Observable clusters of accounts that engage with or are targeted by certain narratives.

Can be:
- Platform-native (subreddit, YouTube channel community, X list, etc.)
- Inferred (accounts that reliably engage with similar signals)

- `id`
- `name` / `description`
- `platform_affinities`
- `observed_characteristics`

## Key Relationships (The Map)

- **Diffusion / Lineage**
  - Item A precedes/mutates_into Item B
  - Narrative moves from Platform X to Platform Y via specific Accounts

- **Amplification**
  - Account amplifies Narrative for specific Audience

- **Targeting**
  - Narrative/Item is framed specifically for Audience type

- **Coordination / Pattern**
  - Multiple Accounts exhibit similar BehavioralSignature around the same Narrative

- **Incentive Flow**
  - Narrative appears to feed into specific outcomes (products, political actions, fundraising, etc.) via Signals

## Storage & Provenance Notes

- Every entity should have a `provenance` object:
  - source_urls
  - capture_timestamps
  - capture_method / adapter_version
  - content_hash where applicable

- Raw public data (when stored) lives under tiered CaptureLevel (see ADR 0002), not in the core graph.

- The graph itself should be relatively lightweight. Heavy artifacts (full video transcripts, large comment sections) are referenced, not embedded.

## Query Patterns We Need to Support (v0.5+)

Using Q (QAnon / the original Q drops) as the first real-world test case:

- "Show me the first 20 Q drops (as Items) and which Accounts reposted or amplified them in the first 72 hours."
- "Which Accounts consistently appear at the leading edge of new Q-related Narratives across platforms?"
- "Show me all Narratives that exhibit both 'prediction failure + reinterpretation' signals and 'monetization funnel' signals."
- "What is the diffusion path of the phrase 'WWG1WGA' from 8chan/8kun into YouTube and Reddit?"
- "Which Audiences received materially different versions of the 'The Storm' framing?"
- "Find accounts that exhibit similar early coordination signatures around Q drops but have not yet been connected to known clusters."
- "Track how specific Q predictions mutated after their stated dates passed."

## Open Questions for Next Iteration (Q Case Study Focus)

- How do we handle identity resolution across platforms? (Same person with different handles) — especially relevant for early Q spreaders who used multiple accounts.
- How sophisticated should Narrative clustering be in v0 vs v1? (Q drops are unusually well-structured with numbers and trip codes, which may give us an easier starting point.)
- Do we need an explicit "Campaign" or "Operation" entity above Narrative? Q itself often presented as a single long-running operation.
- How do we represent "prediction cycles" and "failure handling" as first-class temporal patterns? This is central to understanding Q.

---

This is deliberately minimal. The goal is to start building against something real while leaving room for the North Star.

Next step: Turn this into code (Pydantic models + graph storage choice — SQLite + views, NetworkX for early work, or a real graph DB later).
