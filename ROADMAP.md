# The Túl — Phased Roadmap

## Guiding Philosophy

Deliver **immediate high-value** (excellent origin tracing for individual narratives) before building the harder monitoring/alerting system. A great "investigate this claim right now" tool creates the foundation and user trust needed for the always-on watcher.

Every phase must produce auditable, timestamped, source-linked output.

## Phase 0 — Foundations (Current)

**Status:** Significant progress

- [x] Project directory created at `~/the-tul`
- [x] Initial README + VISION.md reflecting user's full monitoring + ancestry goals
- [x] Two ADRs written and accepted:
  - 0001: ClaimTrace relationship (sibling/companion, interoperability focus)
  - 0002: Storage tiers + disk management (CaptureLevel 0/1/2, accounting, pruning)
- [x] Core data models (`Sighting`, `CaptureLevel`, `TraceReport`)
- [x] Working Typer CLI skeleton (`tul trace`, `tul storage`, etc.)
- [x] Proper Python project layout (`pyproject.toml`, src layout, tests)
- [ ] License decision (leaning Apache 2.0)
- [ ] Full local dev setup instructions + pre-commit

**Deliverable:** We now have a real, runnable foundation with the hardest scoping decisions documented.

## Phase 1 — Deep Ancestry Tracer (MVP that actually works)

**Goal:** Given a claim text, URL, or media, produce the best possible "first known public appearances + lineage" report using reliable public sources.

**Core Features:**
- Input: free text claim, URL, or uploaded image/screenshot
- Key phrase and entity extraction (local LLM or rule-based fallback)
- Wayback Machine CDX + Availability API integration for historical URL discovery and first-capture dating
- archive.is / archive.ph support
- Public web search with date operators (via user API keys or manual guidance + scraping where legal/ethical)
- 4chan archive searches (desuarchive, archived.moe, etc.)
- Reddit historical search where possible (reveddit-style or Pushshift mirrors if available)
- Semantic similarity pass to catch meaningful paraphrases (local embeddings)
- Verification step: for candidate early hits, fetch archived page and confirm presence of the claim
- Output: 
  - Clean timeline (earliest → later)
  - Per-platform "first seen" candidates with confidence + links to live + archived versions
  - Simple variant clusters
  - Full JSON + human-readable Markdown/HTML report with all citations and hashes
- CLI interface (rich tables, progress, export options)

**Non-features (Phase 1):**
- No persistent monitoring yet
- No fancy graph UI (text + simple ASCII or later Mermaid/Graphviz)
- Conservative on platforms we can't reliably date

**Success criteria:**
- For many real-world claims, the tool surfaces earlier or equally early appearances than a skilled human using the same public tools in the same time.
- Every result is reproducible from the report data.
- User can review the raw archived evidence easily.

**Estimated effort:** Significant but achievable in weeks of focused work.

**Current Progress (as of late May 2026):**
- Working `find_earliest_captures()` + verification helpers against the real CDX API.
- CLI `tul trace <url>` already returns real historical data from Wayback.
- First live test successfully returned 2004 captures for a Wikipedia page.
- Basic tests written.

## Phase 2 — Watchlists & Basic Alerting

**Goal:** Move from "tell me about this one thing" to "watch these things for me."

**Features:**
- Local database of watch items: exact phrases, fuzzy phrases, accounts/usernames, domains, topics
- Background poller / scheduler (runs locally, user controls frequency)
- Ingestion adapters for supported sources (start with RSS-heavy ones + Wayback change detection on key pages)
- Simple volume/spike detection (e.g. "this phrase appeared 4x more than baseline in last 6 hours")
- Alert delivery: local desktop notifications (via plyer or similar), log files, optional webhook/ntfy
- History tracking per watched item (the camelcamelcamel "price chart" equivalent — mention count over time)
- Basic provenance attachment: when an alert fires, it can trigger a Phase 1 deep trace automatically

**Data model extensions:**
- Watch
- Observation (timestamped sighting with source + hash)
- AlertEvent

**Challenges addressed in this phase:**
- Respectful polling and backoff
- Clear UI/CLI for managing watches without noise
- Graceful degradation when sources become unavailable

**Success criteria:**
- User can add 10-20 watches and get relevant, low-noise alerts.
- Alerts include direct links to the new sighting + a one-click "run full ancestry trace" action.

## Phase 3 — Richer Context & Visualization

- Interactive local web dashboard (Streamlit, NiceGUI, or custom Next.js if we want polish)
- Proper lineage graphs (who quoted whom, mutation trees)
- Media support: reverse image search integration (TinEye, Google, Yandex via tools) + metadata (ExifTool + InVID-style)
- Account profiling signals (creation date, posting patterns, past associations — all public and cited)
- Export to ClaimTrace-compatible records (or direct integration)

## Phase 4 — Browser Companion & In-Context Use

- Browser extension (or userscript) that:
  - Lets user right-click a post/claim → "Trace with The Túl"
  - Surfaces provenance warnings/badges for watched sources while browsing (local only)
  - Optional "highlight emerging narratives" mode

## Phase 5 — Advanced Narrative Intelligence (Aspirational)

- Embedding-based emerging cluster detection across watched + sampled public data
- Cross-platform cascade reconstruction
- Better intent/incentive signal detection (building on ClaimTrace-style funnel work)
- Optional federation or sharing of non-sensitive provenance graphs (user opt-in)

## Technical Stack (Tentative)

**Core language:** Python 3.11+ (excellent ecosystem for this: waybackpy, playwright, sentence-transformers, networkx, rich, typer, SQLAlchemy, etc.)

**Storage:** SQLite for local-first (easy), with clear path to Postgres if user self-hosts the monitor.

**Capture:** Playwright where needed (with strong sandboxing), direct HTTP + CDX otherwise.

**Embeddings:** Local models via llama.cpp / Ollama / sentence-transformers (no forced cloud dependency).

**UI layers:**
- CLI first (always powerful)
- Local web dashboard second
- Browser extension last

**Interoperability:** Explicit support for exporting/importing records that align with ClaimTrace protocol where it makes sense.

## Open Decisions (Track in ADRs later)

1. Exact integration strategy with ClaimTrace (fork? plugin? sibling project using shared schemas?).
2. Default license.
3. Whether the monitoring component requires a persistent daemon or can be "run on demand + cron".
4. How aggressive to be with unofficial sources (Nitter instances, etc. — they die often).
5. Handling of deleted content (we only ever work with what was archived or user-submitted).

## Contribution & Collaboration

This is currently a user + AI collaborative build. Once the Phase 1 tracer exists and the vision feels solid, we can decide on governance, GitHub presence, and whether to approach the ClaimTrace maintainer about collaboration.

---

*Priorities can shift based on user feedback after each working slice.*
