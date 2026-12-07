# The Túl

**Ancestry for Narratives** — Origin tracing, lineage tracking, and early warning for stories, claims, and information as it moves through the digital world.

> "Everything in the digital world has a timestamp... it ought to be possible to create a program that tracks the origin of all narratives, at least to the first place or places they appeared online."

## The Vision

The Túl is a personal (and potentially self-hostable) tool that answers two core questions about any narrative, claim, or story:

1. **Where did this really come from?** (Deep ancestry + first known public appearances)
2. **What's happening with it right now?** (Monitoring, alerts, and context when it starts peaking)

Inspired by camelcamelcamel's price history tracking, but for information: history, mutations, sources, intent signals, and provenance — delivered fast enough to cut through media frenzies and obfuscation.

## Current Status

**Phase 0 foundations + early implementation in progress.**

We have:
- Clear vision and phased roadmap
- Two Architecture Decision Records (ClaimTrace relationship + storage tiers)
- Working Python package structure with Typer CLI
- Core models for CaptureLevel and Sighting (the fundamental unit of narrative ancestry)
- Strong emphasis on disk transparency from day one

The first real technical milestone (Wayback CDX earliest-capture finder + verification) is next.

## Core Principles (Draft)

- **Evidence and timestamps first.** Every conclusion must be traceable to preserved public sources with clear capture times.
- **Neutral but not toothless.** We surface patterns, first appearances, amplification paths, and incentive signals without turning the tool into a verdict machine.
- **User in control.** Watchlists, alert thresholds, and data sources are yours. No central database of "truth".
- **Respect limits.** We work with what is reliably accessible (archives, public endpoints, user-provided keys) and are transparent about gaps.
- **Composable.** Designed to potentially interoperate with excellent existing work like ClaimTrace's evidence preservation protocol.

## Getting Started (Early but Runnable)

```powershell
cd $HOME/the-tul

# Recommended: use uv (fast) or pip
pip install -e ".[dev]"

# Or with uv (preferred once installed):
# uv pip install -e ".[dev]"

tul --help
tul version
tul storage status

# The sacred placeholder
tul trace "What is the Matrix?"

tul trace "https://example.com/some-post" --level 0
```

The CLI already demonstrates the intended capture levels and storage philosophy.
Real tracing logic is under active development (Phase 1).

## Project Layout (Current)

```
the-tul/
├── README.md
├── VISION.md
├── ROADMAP.md
├── pyproject.toml
├── src/
│   └── thetul/
│       ├── __init__.py
│       ├── models.py          # Sighting, CaptureLevel, TraceReport, etc.
│       └── cli/
│           └── main.py        # `tul` command (trace, storage, version...)
├── docs/
│   └── adr/
│       ├── 0001-claimtrace-relationship-and-scope.md
│       └── 0002-storage-tiers-and-disk-management.md
├── tests/
└── data/                      # User data (gitignored)
```

## Related Work

- **ClaimTrace** (github.com/machinesoul11/ClaimTrace) — Excellent new open-source engine for evidence-preserved claim auditing and neutral reporting. Very aligned philosophy. The Túl may use its protocol for records or act as a companion focused on temporal origin + monitoring.
- Hoaxy / OSoMe (Indiana University)
- SMAT (Social Media Analysis Toolkit)
- InVID Verification tools
- Wayback Machine + archive.is
- KnowYourMeme, fact-checker archives, etc.

## License

MIT. See [LICENSE](LICENSE).

Built with Grok.

---

*Built in the open. Questions, ideas, and contributions welcome once we have a clearer shape.*
