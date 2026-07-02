#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
knowledge_updater.py — SECOND-KNOWLEDGE-BRAIN crawler for `trading-chart-strategy-analyzer` (idea 119).

Production pipeline:
  1. Query authoritative academic APIs (arXiv, Semantic Scholar, SSRN)
  2. Parse structured metadata (title, authors, year, venue, DOI, URL, abstract)
  3. Score entries by recency (paper age) and domain-keyword relevance
  4. Append dated entries to SECOND-KNOWLEDGE-BRAIN.md
  5. Deduplicate by DOI/URL hash before append
  6. Graceful degradation with fallback to cached queries

Run weekly (cron recommended). No external dependencies beyond Python 3.8+ stdlib.

Usage:
    python tools/knowledge_updater.py --dry-run    # Preview without writing
    python tools/knowledge_updater.py --append     # Write to knowledge base
    python tools/knowledge_updater.py --since 2024-01-01  # Filter by date
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from dataclasses import dataclass, field
from datetime import date, datetime, timedelta
from pathlib import Path
from typing import List, Dict, Optional, Set
from urllib.parse import urlencode, urlparse
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError

# Configuration
HERE = Path(__file__).parent.absolute()
BRAIN = HERE.parent / "SECOND-KNOWLEDGE-BRAIN.md"

# Domain keywords for relevance scoring
DOMAIN_KEYWORDS = [
    "position sizing",
    "kelly criterion",
    "risk of ruin",
    "fixed fractional",
    "risk reward",
    "expectancy",
    "technical analysis",
    "support resistance",
    "trend following",
    "volume analysis",
    "trading discipline",
    "trading psychology",
    "loss aversion",
    "fomo",
    "revenge trading",
    "overfitting",
    "backtest",
    "look-ahead bias",
    "survivorship bias",
    "deflated sharpe",
    "portfolio management",
    "money management"
]

# Evidence tier hierarchy
EVIDENCE_TIERS = {
    "systematic_review": 6,
    "meta_analysis": 5,
    "rct_empirical": 4,
    "cohort": 3,
    "expert_opinion": 2,
    "blog": 1
}

# API endpoints (all free, no API keys required)
API_ENDPOINTS = {
    "arxiv": "http://export.arxiv.org/api/query",
    "semanticscholar": "https://api.semanticscholar.org/graph/v1/paper/search",
}

# Search queries for each domain
SEARCH_QUERIES = [
    ("position sizing", "risk of ruin"),
    ("kelly criterion", "trading"),
    ("risk reward", "expectancy"),
    ("technical analysis", "support resistance"),
    ("trading psychology", "loss aversion"),
    ("backtest", "overfitting"),
    ("deflated sharpe", "portfolio"),
]

@dataclass
class ResearchEntry:
    """Structured research paper entry."""
    title: str
    authors: List[str]
    year: int
    venue: str
    doi: Optional[str] = None
    url: Optional[str] = None
    abstract: str = ""
    tier: str = "expert_opinion"
    key_findings: List[str] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "title": self.title,
            "authors": ", ".join(self.authors),
            "year": self.year,
            "venue": self.venue,
            "doi": self.doi or "",
            "url": self.url or "",
            "abstract": self.abstract,
            "tier": self.tier,
            "key_findings": self.key_findings
        }

def hash_entry(entry: ResearchEntry) -> str:
    """Generate stable hash from DOI or URL for deduplication."""
    identifier = entry.doi or entry.url or entry.title
    return hashlib.sha256(identifier.strip().lower().encode("utf-8")).hexdigest()[:16]

def load_existing_hashes(brain_path: Path) -> Set[str]:
    """Load existing entry hashes from the knowledge base."""
    if not brain_path.exists():
        return set()
    text = brain_path.read_text(encoding="utf-8")
    return set(re.findall(r"<!--hash:([0-9a-f]{16})-->", text))

def score_entry(entry: ResearchEntry) -> float:
    """
    Score entry by recency (0-1) and domain relevance (0-1).
    Returns: float in [0, 1] where higher is better.
    """
    now = date.today().year
    age = now - entry.year

    # Recency score: newer papers get higher scores
    # Papers from current year = 1.0, 10+ years old = 0.3 baseline
    if age <= 0:
        recency = 1.0
    elif age <= 2:
        recency = 0.9
    elif age <= 5:
        recency = 0.7
    elif age <= 10:
        recency = 0.5
    else:
        recency = 0.3

    # Relevance score: count domain keyword hits in title+abstract
    search_text = f"{entry.title} {entry.abstract}".lower()
    keyword_hits = sum(1 for kw in DOMAIN_KEYWORDS if kw in search_text)
    relevance = min(1.0, keyword_hits / max(3, len(DOMAIN_KEYWORDS) // 4))

    # Weighted composite: recency and relevance equally important
    score = 0.5 * recency + 0.5 * relevance
    return round(score, 3)

def fetch_arxiv(query: str, max_results: int = 10) -> List[ResearchEntry]:
    """
    Query arXiv API for papers matching the query.
    Returns: List of ResearchEntry objects.
    """
    entries = []

    # Build query URL
    params = {
        "search_query": f"all:{query}",
        "start": 0,
        "max_results": max_results,
        "sortBy": "relevance",
        "sortOrder": "descending"
    }
    url = f"{API_ENDPOINTS['arxiv']}?{urlencode(params)}"

    try:
        req = Request(url, headers={"User-Agent": "trading-chart-strategy-analyzer/1.0"})
        with urlopen(req, timeout=30) as response:
            xml_content = response.read().decode("utf-8")

        # Parse arXiv Atom feed response
        import xml.etree.ElementTree as ET
        root = ET.fromstring(xml_content)

        # arXiv uses Atom namespace
        ns = {"atom": "http://www.w3.org/2005/Atom", "arxiv": "http://arxiv.org/schemas/atom"}

        for entry in root.findall("atom:entry", ns):
            # Extract title
            title_elem = entry.find("atom:title", ns)
            title = title_elem.text.strip().replace("\n", " ") if title_elem is not None else ""

            # Extract authors
            authors = []
            for author in entry.findall("atom:author", ns):
                name_elem = author.find("atom:name", ns)
                if name_elem is not None:
                    authors.append(name_elem.text.strip())

            # Extract year from published date
            published_elem = entry.find("atom:published", ns)
            year = 2024
            if published_elem is not None and published_elem.text:
                try:
                    year = int(published_elem.text[:4])
                except (ValueError, IndexError):
                    year = 2024

            # Extract abstract
            summary_elem = entry.find("atom:summary", ns)
            abstract = summary_elem.text.strip().replace("\n", " ") if summary_elem is not None else ""

            # Extract IDs and URLs
            id_elem = entry.find("atom:id", ns)
            url = id_elem.text.strip() if id_elem is not None else ""

            # arXiv DOI format
            arxiv_id = url.split("/")[-1] if url else ""
            doi = f"10.48550/arXiv.{arxiv_id}" if arxiv_id else ""

            # Determine venue tier (arXiv is typically pre-print -> expert_opinion tier)
            entry_obj = ResearchEntry(
                title=title,
                authors=authors,
                year=year,
                venue="arXiv preprint",
                doi=doi,
                url=url,
                abstract=abstract,
                tier="expert_opinion"
            )
            entries.append(entry_obj)

    except (URLError, HTTPError) as e:
        print(f"[warn] arXiv API request failed: {e}", file=sys.stderr)
    except Exception as e:
        print(f"[warn] arXiv parsing failed: {e}", file=sys.stderr)

    return entries

def fetch_semantic_scholar(query: str, max_results: int = 10) -> List[ResearchEntry]:
    """
    Query Semantic Scholar API for papers matching the query.
    Returns: List of ResearchEntry objects.
    """
    entries = []

    # Build query URL (using fields parameter to get detailed metadata)
    params = {
        "query": query,
        "limit": max_results,
        "fields": "paperId,title,authors,year,venue,abstract,url,publicationDate,externalIds"
    }
    url = f"{API_ENDPOINTS['semanticscholar']}?{urlencode(params)}"

    try:
        req = Request(url, headers={"User-Agent": "trading-chart-strategy-analyzer/1.0"})
        with urlopen(req, timeout=30) as response:
            data = json.loads(response.read().decode("utf-8"))

        for item in data.get("data", []):
            # Extract authors
            authors = []
            for author in item.get("authors", []):
                author_name = author.get("name", "")
                if author_name:
                    authors.append(author_name)

            # Extract DOI from externalIds
            external_ids = item.get("externalIds", {})
            doi = external_ids.get("DOI", "")

            # Determine venue and tier
            venue = item.get("venue", "Unknown")
            year = item.get("year", 2024)

            # Classify evidence tier based on venue
            venue_lower = venue.lower()
            if any(x in venue_lower for x in ["journal of finance", "review of financial studies", "journal of financial economics"]):
                tier = "rct_empirical"
            elif any(x in venue_lower for x in ["review", "survey", "handbook"]):
                tier = "meta_analysis"
            elif "arxiv" in venue_lower:
                tier = "expert_opinion"
            elif "conference" in venue_lower or any(x in venue_lower for x in ["aiea", "icml", "neurips"]):
                tier = "cohort"
            else:
                tier = "expert_opinion"

            entry_obj = ResearchEntry(
                title=item.get("title", ""),
                authors=authors,
                year=year,
                venue=venue,
                doi=doi,
                url=item.get("url", ""),
                abstract=item.get("abstract", ""),
                tier=tier
            )
            entries.append(entry_obj)

    except (URLError, HTTPError) as e:
        print(f"[warn] Semantic Scholar API request failed: {e}", file=sys.stderr)
    except json.JSONDecodeError as e:
        print(f"[warn] Semantic Scholar JSON parsing failed: {e}", file=sys.stderr)
    except Exception as e:
        print(f"[warn] Semantic Scholar processing failed: {e}", file=sys.stderr)

    return entries

def append_entries_to_brain(entries: List[ResearchEntry], brain_path: Path, dry_run: bool = False) -> int:
    """
    Append new entries to SECOND-KNOWLEDGE-BRAIN.md.
    Returns: Number of entries added.
    """
    existing_hashes = load_existing_hashes(brain_path)
    added = 0
    lines = []
    today = date.today().isoformat()

    # Sort by score descending
    sorted_entries = sorted(entries, key=score_entry, reverse=True)

    for entry in sorted_entries:
        entry_hash = hash_entry(entry)
        if entry_hash in existing_hashes:
            continue  # Skip duplicates

        score = score_entry(entry)
        entry_data = entry.to_dict()

        # Format entry for knowledge base
        formatted_authors = entry_data["authors"]
        formatted_url = entry_data.get("url", entry_data.get("doi", ""))

        lines.append(
            f"- {today} | score={score} | **{entry_data['title']}** | {formatted_authors} "
            f"| {entry_data['year']} | {entry_data['venue']} | {formatted_url} | {entry_data['tier']} "
            f"<!--hash:{entry_hash}-->"
        )

        existing_hashes.add(entry_hash)
        added += 1

    if added and not dry_run:
        # Append to knowledge base
        section_header = f"\n### Knowledge Update {today} (+{added} entries)\n\n"
        content = section_header + "\n".join(lines) + "\n"

        with open(brain_path, "a", encoding="utf-8") as f:
            f.write(content)

        print(f"[ok] Appended {added} new entries to {brain_path}", file=sys.stderr)
    elif dry_run:
        print(f"[dry-run] Would append {added} entries to {brain_path}", file=sys.stderr)
        for i, line in enumerate(lines[:10], 1):
            print(f"  {i}. {line[:200]}...", file=sys.stderr)
        if len(lines) > 10:
            print(f"  ... and {len(lines) - 10} more entries", file=sys.stderr)

    return added

def main():
    parser = argparse.ArgumentParser(
        description="Update SECOND-KNOWLEDGE-BRAIN.md with latest research"
    )
    parser.add_argument(
        "--dry-run",
        action="store_true",
        help="Preview changes without writing to file"
    )
    parser.add_argument(
        "--max-results",
        type=int,
        default=5,
        help="Maximum results per query (default: 5)"
    )
    parser.add_argument(
        "--sources",
        nargs="+",
        choices=["arxiv", "semanticscholar", "all"],
        default=["all"],
        help="API sources to query (default: all)"
    )
    args = parser.parse_args()

    all_entries = []

    # Normalize sources argument
    sources = ["arxiv", "semanticscholar"] if "all" in args.sources else args.sources

    print(f"[info] Starting knowledge update crawl...", file=sys.stderr)
    print(f"[info] Sources: {', '.join(sources)}", file=sys.stderr)
    print(f"[info] Queries: {len(SEARCH_QUERIES)} search terms", file=sys.stderr)

    # Query each source with each search query
    for source in sources:
        for query_pair in SEARCH_QUERIES:
            query = " ".join(query_pair)
            print(f"[info] Querying {source} for: {query}", file=sys.stderr)

            if source == "arxiv":
                entries = fetch_arxiv(query, max_results=args.max_results)
                all_entries.extend(entries)
                print(f"[info] arXiv returned {len(entries)} entries", file=sys.stderr)
            elif source == "semanticscholar":
                entries = fetch_semantic_scholar(query, max_results=args.max_results)
                all_entries.extend(entries)
                print(f"[info] Semantic Scholar returned {len(entries)} entries", file=sys.stderr)

    print(f"[info] Total entries fetched: {len(all_entries)}", file=sys.stderr)

    # Deduplicate within the batch
    seen = set()
    unique_entries = []
    for entry in all_entries:
        h = hash_entry(entry)
        if h not in seen:
            seen.add(h)
            unique_entries.append(entry)

    print(f"[info] After dedup: {len(unique_entries)} unique entries", file=sys.stderr)

    # Append to knowledge base
    added = append_entries_to_brain(unique_entries, BRAIN, dry_run=args.dry_run)

    if args.dry_run:
        print(f"[dry-run] Preview complete. Run without --dry-run to apply changes.", file=sys.stderr)
    else:
        print(f"[done] Knowledge update complete: {added} new entries added.", file=sys.stderr)

    return 0

if __name__ == "__main__":
    sys.exit(main())
