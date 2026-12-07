# The Túl — Core Mandate (June 2026)

**Status:** Accepted direction. This document supersedes earlier framing where it conflicts.

## The Bare Minimum the User Wants

> "At the bare minimum I want something (as limited as it may be) that crawls the social media platforms that builds a map of who's saying what for who and why using only publicly available data. I want something that shows me something no one has ever seen before because no one even knew to ask."

This is now the primary mandate for The Túl.

### Breakdown of the Mandate

- **Crawl social media platforms** using only publicly available data.
- Build a **map** that answers:
  - **Who's saying what** — Accounts and their specific claims/statements.
  - **For who** — Target audiences, communities, amplification networks, filter bubbles.
  - **And why** — Observable signals of intent, incentive, coordination, emotional drivers, or strategic purpose (neutral descriptors only).
- **Public data only** — No private accounts, no login-required scraping, no data that requires violating platform terms in an aggressive way. We stay in the light.
- **Novel discovery** — The system should enable insights that are not easily available through existing tools (Hoaxy, SMAT, commercial narrative intelligence platforms, etc.). It should surface structures, patterns, and early signals that people didn't know to look for.

## What "The Map" Actually Means

We are building a **queryable graph of public narrative activity**, not just a timeline or a list of posts.

Core entities (initial model):
- **Account** — Public profile/handle with observable traits (age, posting patterns, past associations, network position).
- **Item** — A post, video, comment, thread, or piece of content (with timestamp, platform, text/media, engagement signals).
- **Narrative / Claim Cluster** — A group of semantically similar statements evolving over time.
- **Signal** — Observable indicators (urgency language, monetization funnels, coordination markers, emotional valence, repetition patterns, audience targeting).
- **Audience / Community** — Observable clusters of accounts that engage with or are targeted by certain narratives.
- **Amplification Path** — How a narrative moved from one set of accounts to another.

Relationships we want to capture:
- Account → posted Item
- Item → contains / advances Narrative
- Account → amplifies / targets Audience
- Narrative → carries Signal(s)
- Item A → influenced / preceded / mutated from Item B (cross-platform lineage)

The goal is to make these relationships visible and queryable so new questions become possible.

## "Something No One Has Ever Seen"

This is the aspirational part. Examples of the kind of novel visibility we want to enable:

- Early "proto-clusters": Small groups of accounts (sometimes across platforms) pushing very similar framing days or weeks before a narrative goes mainstream.
- Cross-platform mutation trees with attribution (how a claim changed as it jumped from X → YouTube → Reddit → news).
- Audience overlap graphs: Which communities are being hit with coordinated but differently framed versions of the same narrative.
- Incentive and benefit mapping: When a narrative appears, what observable funnels or outcomes consistently follow (specific products, political actions, fundraising, etc.).
- "First mover" signatures: Characteristic patterns in accounts that reliably appear at the leading edge of certain types of narratives.
- Differential promotion: How the same search or topic surfaces differently depending on apparent user context (via volunteer or manual contribution).

If the tool only shows what existing dashboards already show, it has failed this part of the mandate.

## Scope Boundaries (Important)

**In scope for the minimum:**
- Public profiles, public posts, public search results, public comments.
- Platforms where meaningful public data can still be accessed (YouTube and Reddit are currently the strongest; X is difficult but not impossible via search; others vary).
- Local or self-hosted operation where possible.
- Strong focus on evidence, timestamps, and citability (building on earlier ClaimTrace alignment thinking).
- Tools that let a human ask new questions and see unexpected patterns.

**Explicitly out of scope for the bare minimum:**
- Private or login-walled data.
- Real-time high-volume firehose ingestion (we are not competing with commercial platforms).
- Automated illegal or high-risk scraping at massive scale.
- Making definitive claims about "intent" or "coordination" — we surface observable signals and let humans interpret.
- The full distributed volunteer SETI@home model (interesting long-term direction, but not required for the minimum).

## Platform Prioritization (Realistic 2026 Public Data)

Current rough ordering based on public data accessibility:

1. **YouTube** — Best current public data environment (metadata, descriptions, comments via yt-dlp and public APIs where available).
2. **Reddit** — Searchable, comment threads, subreddit structure. Post-Pushshift options exist but are limited.
3. **Public web + search engines** — Google/Bing/DuckDuckGo dorking, news sites, blogs.
4. **X (Twitter)** — Severely degraded. Public search + some third-party frontends (fragile).
5. **Others** (TikTok, Instagram, Truth Social, Twitch) — Mostly limited to what leaks into search engines or public profiles.

We will start narrow and deep rather than trying to crawl everything poorly.

## Relationship to Earlier Work

- The Wayback Machine work remains useful as one data source for web pages and older content, but it is no longer the center.
- ClaimTrace alignment (evidence preservation, neutral signals, source linking) remains philosophically valuable and should be designed for interoperability where practical.
- The distributed volunteer idea is kept as a possible future expansion path for overcoming public data limitations, not the starting point.

## Success Criteria for the Minimum Viable Map

- A user can point the system at a topic or narrative and get back a structured map showing key accounts, how the framing evolved across platforms, observable signals, and audience clusters.
- The system surfaces at least one connection or pattern that the user did not already know about and could not easily discover with existing free tools.
- All data shown is traceable back to specific public items with timestamps.
- The tool makes it easier to ask "why is this spreading here and not there?" or "who moved first on this framing?" than current alternatives.

---

This document locks the direction. Everything else (architecture, data model, platform adapters, UI) should be judged against this mandate.

Last updated: June 2026
