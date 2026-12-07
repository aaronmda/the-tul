# The Túl — Vision

## The Core Idea (Updated Mandate)

**Bare minimum goal (locked June 2026):**

Build something that crawls social media platforms using only publicly available data and constructs a queryable map of:

- **Who's saying what**
- **For whom** (which audiences and communities)
- **And why** (observable signals of purpose, incentive, coordination, or strategic framing)

The system must enable genuinely novel discoveries — patterns and structures that people didn't previously know to look for.

This is more ambitious than simple origin tracing or monitoring. It is about making the mechanics of public narrative propagation visible in ways current tools do not.

User's explicit framing: "I want something that shows me something no one has ever seen before because no one even knew to ask."

## Refined Ambition (Locked Mandate)

The primary goal is no longer just historical origin tracing or simple alerts. It is the construction of a **public-data narrative map** that reveals relationships and patterns that are currently invisible or extremely laborious to assemble manually.

Core questions the system should help answer:
- Who are the consistent early movers on specific types of narratives?
- How does the same underlying claim get reframed differently for different audiences?
- What observable signals (language patterns, account behaviors, cross-posting structures, incentive markers) reliably appear when certain kinds of influence operations are underway?
- Which communities are being deliberately targeted with coordinated but differently worded versions of a story?
- What does the actual diffusion graph look like when you can see across platforms?

The "something no one has ever seen" requirement means we prioritize features that enable discovery over features that only monitor things the user already knows to watch.

## What "Success" Looks Like

For any given narrative or claim the user cares about, The Túl should be able to produce (quickly and with citations):

- A **timeline of first known appearances** per platform/source (with links to archived versions).
- **Variant detection** — paraphrases, mutations, and their first sightings.
- **Amplification graph** — who picked it up early, which communities, cross-posting patterns.
- **Signal layer** — monetization funnels, coordinated posting patterns, account age/behavior flags, etc. (neutral descriptors only).
- For watched items: **history + current trajectory + alerts**.

The output should feel like a high-quality intelligence brief that a careful researcher or journalist would be proud to have generated manually, but produced in minutes instead of hours.

## Scope Boundaries (Important)

We deliberately do **not** aim for:
- "Tracking all narratives on the internet" (impossible at individual scale).
- Determining ultimate "truth" or issuing legal/moral verdicts on people.
- Relying on private data or illegal scraping.

We **do** aim for:
- The best possible reconstruction using public, archivable, timestamped sources.
- Local-first or self-hosted operation so the user controls the data.
- Transparency about what we could *not* see (gaps are features, not bugs).

## Data Sources (Public Data Focus)

Priority is on platforms and methods where meaningful public data can still be accessed in 2026:

- **YouTube** (currently one of the strongest for public metadata, descriptions, and comments)
- **Reddit** (search, subreddits, comment threads)
- Public web + search engine dorking
- X/Twitter (limited to public search and whatever leaks outward; very constrained)
- 4chan-style archives (still relatively open for certain topics)
- Manual user contribution of public links and screenshots (always supported)

We explicitly accept that coverage will be partial and noisy. The goal is not comprehensive surveillance of all social media, but the construction of useful, queryable maps from whatever public data we can responsibly gather.

Longer-term ideas (distributed volunteer nodes, browser-based contribution, etc.) are kept as possible ways to improve coverage without violating the "public data only" rule.

## Relationship to ClaimTrace

ClaimTrace remains a philosophically aligned project (evidence linking, neutral signals, separation of observation from conclusion). We will keep the data model designed so that narrative map data can be exported in shapes useful to ClaimTrace-style auditing when desired.

However, The Túl's primary focus has shifted toward graph-oriented mapping of public social activity ("who's saying what, for whom, and why") rather than deep per-claim evidence preservation. They are complementary tools, not the same tool.

## Non-Goals / Anti-Goals

- Do not become a general "fact checker" that hands out verdicts.
- Do not promise real-time coverage of closed platforms without sustainable access methods.
- Do not centralize user data.
- Avoid feature creep into full social media client territory.

## Success Metrics (Aligned to Current Mandate)

- A user can explore a topic and discover at least one structural pattern (account clusters, cross-platform reframing, early mover signatures, audience targeting, etc.) that they could not easily see with existing public tools.
- The system produces a usable "map" (graph + signals) of who's advancing a narrative, which communities it reaches, and what observable drivers appear to be present.
- All relationships shown are traceable to specific public items with timestamps.
- The tool makes new questions answerable that were previously too tedious to investigate manually.

## Name

"The Túl" — chosen by the originator of the idea. (Further notes on meaning/pronunciation welcome.)

---

*This document will evolve as we build and learn. Last major update: initial skeleton.*
