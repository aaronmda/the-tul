# The Túl — First Case Study: Q (QAnon / The Q Operation)

**Chosen by the user as the initial real-world test case for the data model.**

## Why Q is the right first example

- **Over a decade of digital footprint** (precursors + full movement from late 2017 onward).
- **Massive volume of public primary source material** — the original "Q drops" are still archived in multiple places.
- **Extremely high real-world impact** across politics, media, and culture.
- **Rich in the exact things we want to model**:
  - Anonymous / pseudonymous "who" (tripcodes, early accounts, later public faces)
  - Clear narrative evolution and mutation over years
  - Cross-platform spread (4chan → 8chan → 8kun → Reddit → Twitter/X → YouTube → Telegram → Facebook → mainstream)
  - Observable audience targeting and reframing for different groups
  - Strong "why" signals (political power, financial grifting, identity, apocalyptic framing, etc.)
  - Coordination patterns, prediction cycles, and failure handling
- **"Very sus"** — perfect for testing whether the model can surface structural patterns without jumping to conclusions.

This is not chosen for political reasons. It is chosen because it is one of the richest, longest-running, most heavily documented public information phenomena of the last decade. If the model can't usefully represent Q, it won't be very good at representing anything else complex.

## Scope for the First Data Model Examples

For the initial version of the data model, we will focus on:

1. The original **Q drops** (the numbered posts from the tripcode "Q" on 4chan/8chan/8kun).
2. Early amplification accounts and communities that surfaced and spread the drops.
3. Major recurring narratives that emerged from the drops (e.g. "The Storm", "WWG1WGA", specific predictions about arrests, the "plan", etc.).
4. Observable platform shifts and reframing as the movement moved from imageboards into more mainstream social media.
5. Clear signals (prediction accuracy tracking, monetization patterns, coordination markers, audience-specific language).

We are **not** starting with the entire global QAnon ecosystem at once. We start with the core "Q" signal and its direct early descendants.

## How Q Maps to the Current Data Model (v0)

### Accounts
- The original Q tripcode(s) on 4chan/8chan/8kun (treated as a single persistent anonymous/pseudonymous source)
- Early "baker" accounts on 8chan
- Notable early spreader accounts on Twitter, Reddit, YouTube
- Later public-facing accounts that became prominent interpreters

Example:
- Account: `Q` on 8kun
  - platform: `8kun`
  - platform_id: tripcode identifier(s)
  - first_seen_at: ~2017-10
  - observed_attributes: { "posting_style": "cryptic drops", "consistency": "intermittent" }

### Items
- Individual Q drops (the actual numbered posts)
- Early reposts/screenshots on other platforms
- "Baking" threads
- Major videos and threads that translated drops into more accessible language

### Narratives / Claim Clusters
- "The Storm is coming"
- "Trust the plan"
- Specific high-profile predictions (e.g. "Hillary's arrest", "mass arrests in October 2017", "the wall", etc.)
- The evolution of "Q" from a single tripcode into a broader mythology

### Signals (the "why" layer we care about most)

Strong candidates visible in Q data:

- **Prediction / Failure Handling Signals**
  - Date-specific predictions that passed or failed
  - Post-hoc reinterpretation patterns ("it was a metaphor", "it was 5D chess", "disinfo is necessary")

- **Coordination / Timing Signals**
  - Near-simultaneous posting across multiple platforms by early accounts
  - Use of identical phrasing across unrelated accounts shortly after drops

- **Incentive / Funnel Signals**
  - Accounts that began selling Q-related merchandise, courses, or "insider" access
  - Shift from pure drops to monetized content

- **Audience Targeting Signals**
  - Different language used when drops were interpreted for Christian audiences vs. libertarian vs. general conspiracy vs. mainstream conservative

- **Identity & Authority Signals**
  - Constant reinforcement of "Q is real / military intelligence" framing
  - Attacks on questioners as "shills" or "not awake"

## Example Queries We Want the Model to Support (Q-flavored)

- "Show me the first 10 Q drops and which accounts reposted them within the first 48 hours."
- "Which recurring predictions from Q had the highest rate of public reinterpretation after the date passed?"
- "Find accounts that began exhibiting monetization signals within 90 days of first posting Q-related content."
- "Map the diffusion of the phrase 'WWG1WGA' from imageboards into YouTube and Reddit."
- "Show me the earliest accounts that consistently posted Q content on both 8chan and Twitter."
- "Identify clusters of accounts that used near-identical language to describe 'the plan' in the first six months."

## Risks and Guardrails for This Case Study

Because Q is politically charged, we must be especially disciplined:

- Every entity and relationship must be backed by specific public Items with timestamps.
- We do **not** model "who Q really is" as a conclusion. We can model observable patterns around the tripcode(s) and early accounts.
- Signals must remain descriptive ("this account began linking to a merch store 3 weeks after first posting Q content") rather than accusatory.
- The goal is understanding the mechanics of how this particular information phenomenon worked, not proving or disproving the underlying mythology.

This case study will be the first serious stress test of whether The Túl can produce clarity on something deliberately designed to be confusing and opaque.

## Next Steps for This Example

1. Finalize enough of the data model to represent the above.
2. Identify the best public archives of the raw Q drops (there are several well-known complete dumps).
3. Build the first minimal ingestion path for structured text data like the drops (easier than scraping live platforms initially).
4. Start manually or semi-manually encoding a small set of early Q drops + early amplification as the first real dataset.

This is where the real work begins.

---

**Status:** Chosen as the first deep case study. Work in progress.
