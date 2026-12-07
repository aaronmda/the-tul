"""
Core data models for The Túl.

These are intentionally designed to be mappable to ClaimTrace's source/evidence
records for future interoperability (see ADR 0001).
"""

from __future__ import annotations

from datetime import datetime
from enum import IntEnum
from typing import Optional
from uuid import UUID, uuid4

from pydantic import BaseModel, Field


class CaptureLevel(IntEnum):
    """
    Tiered capture fidelity. Directly controls disk usage.

    See ADR 0002 for full rationale and policy.
    """
    METADATA_ONLY = 0      # URL + timestamp + hash + excerpt + archive links. Tiny.
    TEXT_EVIDENCE = 1      # + full extracted text / HTML. Good reports.
    FULL_ARTIFACT = 2      # + screenshot + media. Heaviest.


class Sighting(BaseModel):
    """
    A single observed instance of a narrative/claim at a point in time.

    This is the fundamental unit of "ancestry".
    Every Sighting must be traceable to a preserved public source + capture time.
    """
    id: UUID = Field(default_factory=uuid4)
    url: str
    canonical_url: Optional[str] = None

    # Temporal data (the heart of the "Ancestry" mission)
    claimed_at: Optional[datetime] = None          # When the page claims the content existed
    first_captured_at: Optional[datetime] = None   # Earliest known archive timestamp (Wayback etc.)
    captured_at: datetime                          # When *we* observed/preserved it

    # Content
    title: Optional[str] = None
    excerpt: Optional[str] = None                  # Short relevant quote
    full_text: Optional[str] = None                # Only populated at Level 1+

    # Integrity & provenance
    content_hash: Optional[str] = None             # sha256 of normalized content
    archive_url: Optional[str] = None              # Wayback or archive.is link
    capture_level: CaptureLevel = CaptureLevel.TEXT_EVIDENCE

    # Discovery metadata
    discovered_via: str                            # "wayback-cdx", "manual", "4chan-archive", etc.
    platform: Optional[str] = None                 # "web", "x.com", "4chan", "reddit", ...

    # Future: relationships
    # parent_sighting_ids: list[UUID] = Field(default_factory=list)
    # variant_of_id: Optional[UUID] = None

    model_config = {"validate_assignment": True}


class TraceRequest(BaseModel):
    """User input for a one-shot origin trace."""
    query: str                                     # Raw claim text or URL
    max_candidates: int = 20
    min_capture_level: CaptureLevel = CaptureLevel.TEXT_EVIDENCE
    include_semantic_variants: bool = True


class TraceReport(BaseModel):
    """The primary output of Phase 1."""
    id: UUID = Field(default_factory=uuid4)
    query: str
    generated_at: datetime = Field(default_factory=datetime.utcnow)

    earliest_sightings: list[Sighting] = Field(default_factory=list)
    all_sightings: list[Sighting] = Field(default_factory=list)

    summary: str = ""
    notes: list[str] = Field(default_factory=list)   # Limitations, gaps, etc.

    total_storage_used_bytes: int = 0
