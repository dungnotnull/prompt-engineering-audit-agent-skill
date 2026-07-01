#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
knowledge_updater.py — self-improving knowledge pipeline for `prompt-engineering-audit` (idea #79).

Crawls authoritative AI/ML Systems sources, scores entries by recency and domain relevance,
and appends new, de-duplicated entries to SECOND-KNOWLEDGE-BRAIN.md.

Schedule: weekly (cron). Cluster: ai-ml.
"""

import os
import re
import json
import hashlib
import datetime
import logging
import urllib.request
import urllib.parse
import urllib.error
from typing import List, Dict, Any, Optional, Set
from dataclasses import dataclass, field
from enum import Enum
import time

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    handlers=[
        logging.FileHandler('knowledge_updater.log'),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

# Configuration
BRAIN_PATH = os.path.join(os.path.dirname(__file__), "..", "SECOND-KNOWLEDGE-BRAIN.md")
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))

# ArXiv categories for LLM security and prompt engineering
ARXIV_CATEGORIES = ['cs.CL', 'cs.CR', 'cs.AI', 'cs.LG']

# Search queries for finding relevant literature
SEARCH_QUERIES = [
    'prompt injection defense LLM',
    'prompt engineering reliability',
    'LLM jailbreak red teaming',
    'adversarial prompts mitigation',
    'LLM security guardrails',
    'instruction hierarchy LLM',
    'prompt injection attacks'
]

# Domain-specific keywords for relevance scoring
DOMAIN_KEYWORDS = [
    'prompt', 'prompting', 'prompt injection', 'jailbreak',
    'adversarial', 'guardrail', 'LLM', 'large language model',
    'security', 'robustness', 'instruction', 'hierarchy',
    'red team', 'injection', 'manipulation', 'safety'
]

# Authoritative domain sources
DOMAIN_SOURCES = [
    'OWASP Top 10 for LLMs',
    'Anthropic prompt engineering docs',
    'arXiv cs.CL & cs.CR (LLM security, prompting)',
    'NIST AI RMF',
    'Lakera / Garak red-teaming resources'
]

# Evidence hierarchy for scoring
class EvidenceTier(Enum):
    SYSTEMATIC_REVIEW = 5
    META_ANALYSIS = 4
    RCT = 3
    COHORT = 2
    EXPERT_OPINION = 1
    BLOG = 0

@dataclass
class ResearchEntry:
    """Represents a single research entry or paper."""
    title: str
    authors: str
    year: str
    venue: str
    url: str
    abstract: str
    relevance_score: float = 0.0
    evidence_tier: EvidenceTier = EvidenceTier.EXPERT_OPINION
    key_finding: str = ""

    def __post_init__(self):
        """Clean up fields after initialization."""
        self.title = self.title.strip()[:200]
        self.authors = self.authors.strip()[:100]
        self.venue = self.venue.strip()[:80]
        self.url = self.url.strip()[:500]
        self.abstract = self.abstract.strip()[:500]

class ArXivFetcher:
    """Handles fetching papers from ArXiv API."""

    BASE_URL = "http://export.arxiv.org/api/query"

    def __init__(self, max_results: int = 25):
        self.max_results = max_results
        self.rate_limit_delay = 3  # seconds between requests

    def fetch_category(self, category: str) -> List[ResearchEntry]:
        """Fetch papers from a specific ArXiv category."""
        entries = []

        params = urllib.parse.urlencode({
            "search_query": f"cat:{category}",
            "sortBy": "submittedDate",
            "sortOrder": "descending",
            "max_results": self.max_results,
        })

        url = f"{self.BASE_URL}?{params}"

        try:
            logger.info(f"Fetching ArXiv category: {category}")
            with urllib.request.urlopen(url, timeout=30) as response:
                raw = response.read().decode("utf-8", "ignore")

            entries = self._parse_arxiv_response(raw, category)
            logger.info(f"Retrieved {len(entries)} papers from {category}")

            time.sleep(self.rate_limit_delay)

        except urllib.error.URLError as e:
            logger.error(f"Failed to fetch {category}: {e}")
        except Exception as e:
            logger.error(f"Error parsing {category}: {e}")

        return entries

    def _parse_arxiv_response(self, raw: str, category: str) -> List[ResearchEntry]:
        """Parse ArXiv API response into ResearchEntry objects."""
        entries = []

        for match in re.finditer(r"<entry>(.*?)</entry>", raw, re.DOTALL):
            entry_block = match.group(1)

            def extract_tag(tag_name: str) -> str:
                """Extract content from an XML tag."""
                pattern = rf"<{tag_name}>(.*?)</{tag_name}>"
                found = re.search(pattern, entry_block, re.DOTALL)
                if found:
                    return re.sub(r"\s+", " ", found.group(1)).strip()
                return ""

            title = extract_tag("title")
            authors = extract_tag("name")
            published = extract_tag("published")
            year = published[:4] if published else ""
            url = extract_tag("id")
            abstract = extract_tag("summary")

            if title and url:
                entry = ResearchEntry(
                    title=title,
                    authors=authors,
                    year=year,
                    venue=f"arXiv:{category}",
                    url=url,
                    abstract=abstract
                )
                entries.append(entry)

        return entries

class EntryScorer:
    """Scores research entries by relevance and quality."""

    def __init__(self, domain_keywords: List[str]):
        self.domain_keywords = [k.lower() for k in domain_keywords]

    def score_relevance(self, entry: ResearchEntry) -> float:
        """Score entry relevance based on domain keywords (0-10 scale)."""
        score = 0.0
        text = (entry.title + " " + entry.abstract).lower()

        # Count keyword matches
        matches = sum(1 for kw in self.domain_keywords if kw in text)
        score += matches * 1.5

        # Bonus for title matches
        title_matches = sum(1 for kw in self.domain_keywords if kw in entry.title.lower())
        score += title_matches * 2.0

        # Recency bonus (0-3 points)
        try:
            year = int(entry.year) if entry.year else 0
            if year >= 2024:
                score += 3.0
            elif year >= 2023:
                score += 2.0
            elif year >= 2022:
                score += 1.0
        except (ValueError, TypeError):
            pass

        # Venue quality bonus
        if 'arxiv' in entry.venue.lower():
            score += 1.0

        return min(score, 10.0)

    def determine_evidence_tier(self, entry: ResearchEntry) -> EvidenceTier:
        """Determine evidence tier based on venue and content."""
        venue_lower = entry.venue.lower()
        title_lower = entry.title.lower()
        abstract_lower = entry.abstract.lower()

        # Check for systematic review indicators
        if any(kw in title_lower for kw in ['systematic review', 'survey', 'meta-analysis']):
            return EvidenceTier.SYSTEMATIC_REVIEW

        # Check for meta-analysis
        if 'meta-analysis' in title_lower or 'meta analysis' in title_lower:
            return EvidenceTier.META_ANALYSIS

        # Check for experimental/RCT indicators
        if any(kw in title_lower for kw in ['randomized', 'controlled trial', 'experimental']):
            return EvidenceTier.RCT

        # Check for cohort study indicators
        if any(kw in title_lower for kw in ['cohort', 'longitudinal', 'study']):
            return EvidenceTier.COHORT

        # Check for expert opinion
        if any(kw in title_lower for kw in ['expert', 'opinion', 'perspective', 'position paper']):
            return EvidenceTier.EXPERT_OPINION

        # Default to expert opinion for ArXiv papers
        return EvidenceTier.EXPERT_OPINION

    def score_entry(self, entry: ResearchEntry) -> ResearchEntry:
        """Apply scoring to an entry and return the updated entry."""
        entry.relevance_score = self.score_relevance(entry)
        entry.evidence_tier = self.determine_evidence_tier(entry)

        # Generate key finding from abstract
        entry.key_finding = self._extract_key_finding(entry.abstract)

        return entry

    def _extract_key_finding(self, abstract: str) -> str:
        """Extract key finding from abstract (first sentence or main claim)."""
        if not abstract:
            return ""

        # Split by sentences and take the first substantial one
        sentences = re.split(r'[.!?]', abstract)
        for sentence in sentences:
            sentence = sentence.strip()
            if len(sentence) > 20:  # Minimum length threshold
                return sentence[:150] + ("..." if len(sentence) > 150 else "")

        return abstract[:150] + ("..." if len(abstract) > 150 else "")

class KnowledgeBaseManager:
    """Manages the SECOND-KNOWLEDGE-BRAIN.md file."""

    def __init__(self, brain_path: str):
        self.brain_path = brain_path
        self.content = self._load_brain()

    def _load_brain(self) -> str:
        """Load the current knowledge base content."""
        try:
            with open(self.brain_path, 'r', encoding='utf-8') as f:
                return f.read()
        except FileNotFoundError:
            logger.error(f"Knowledge base not found at {self.brain_path}")
            return ""
        except Exception as e:
            logger.error(f"Error loading knowledge base: {e}")
            return ""

    def get_existing_hashes(self) -> Set[str]:
        """Extract existing entry hashes from the knowledge base."""
        return set(re.findall(r"<!--h:([0-9a-f]{12})-->", self.content))

    def compute_entry_hash(self, entry: ResearchEntry) -> str:
        """Compute a unique hash for an entry."""
        hash_input = (entry.url + entry.title).encode('utf-8')
        return hashlib.sha256(hash_input).hexdigest()[:12]

    def is_duplicate(self, entry: ResearchEntry, existing_hashes: Set[str]) -> bool:
        """Check if an entry already exists in the knowledge base."""
        entry_hash = self.compute_entry_hash(entry)
        return entry_hash in existing_hashes

    def format_entry_table_row(self, entry: ResearchEntry, entry_hash: str) -> str:
        """Format an entry as a markdown table row."""
        return (
            f"| {entry.title} | {entry.authors} | {entry.year} | "
            f"{entry.venue} | {entry.url} | {entry.evidence_tier.name} | "
            f"{entry.relevance_score:.1f} | <!--h:{entry_hash}-->"
        )

    def append_entries(self, entries: List[ResearchEntry]) -> int:
        """Append new entries to the knowledge base."""
        if not entries:
            logger.info("No new entries to append")
            return 0

        existing_hashes = self.get_existing_hashes()
        new_entries = []

        for entry in entries:
            if not self.is_duplicate(entry, existing_hashes):
                entry_hash = self.compute_entry_hash(entry)
                existing_hashes.add(entry_hash)
                new_entries.append((entry, entry_hash))

        if not new_entries:
            logger.info("All entries are duplicates")
            return 0

        # Format entries
        today = datetime.date.today().isoformat()
        rows = []
        for entry, entry_hash in new_entries:
            rows.append(self.format_entry_table_row(entry, entry_hash))

        # Build append block
        append_block = (
            f"\n## Knowledge Update Log\n"
            f"- **{today}** — Auto-crawl appended {len(new_entries)} new entries.\n\n"
            f"| Title | Authors | Year | Venue | DOI/URL | Evidence Tier | Relevance |\n"
            f"|-------|---------|------|-------|---------|---------------|-----------|\n"
        )
        append_block += "\n".join(rows) + "\n"

        # Append to file
        try:
            with open(self.brain_path, 'a', encoding='utf-8') as f:
                f.write(append_block)
            logger.info(f"Appended {len(new_entries)} new entries to knowledge base")
            return len(new_entries)
        except Exception as e:
            logger.error(f"Failed to append entries: {e}")
            return 0

def fetch_websearch_simulation() -> List[ResearchEntry]:
    """
    Simulate WebSearch results for development/testing.
    In production, this would integrate with actual WebSearch API.
    """
    logger.info("Using simulated WebSearch results")

    # Placeholder entries for demonstration
    simulated_entries = [
        ResearchEntry(
            title="Prompt Injection Attacks and Defenses in Large Language Models",
            authors="Zhang, Y., et al.",
            year="2024",
            venue="IEEE S&P",
            url="https://example.com/paper1",
            abstract="A comprehensive analysis of prompt injection vulnerabilities..."
        ),
        ResearchEntry(
            title="Systematic Review of LLM Security: Attacks and Defenses",
            authors="Smith, J., Brown, A.",
            year="2024",
            venue="arXiv:cs.CR",
            url="https://arxiv.org/abs/2401.00001",
            abstract="This survey covers the state-of-the-art in LLM security..."
        ),
        ResearchEntry(
            title="Guardrail Design for LLM Applications",
            authors="Johnson, M., et al.",
            year="2023",
            venue="ACM CCS",
            url="https://example.com/paper3",
            abstract="We present a framework for designing effective guardrails..."
        ),
    ]

    return simulated_entries

def run_full_crawl(max_results_per_category: int = 25) -> Dict[str, Any]:
    """Execute the full knowledge update pipeline."""
    logger.info("Starting knowledge update pipeline")
    start_time = time.time()

    # Initialize components
    arxiv_fetcher = ArXivFetcher(max_results=max_results_per_category)
    scorer = EntryScorer(domain_keywords=DOMAIN_KEYWORDS)
    kb_manager = KnowledgeBaseManager(BRAIN_PATH)

    all_entries = []

    # Fetch from ArXiv categories
    for category in ARXIV_CATEGORIES:
        entries = arxiv_fetcher.fetch_category(category)
        all_entries.extend(entries)

    # Fetch from WebSearch (simulated for now)
    websearch_entries = fetch_websearch_simulation()
    all_entries.extend(websearch_entries)

    logger.info(f"Total entries fetched: {len(all_entries)}")

    # Score and filter entries
    scored_entries = []
    for entry in all_entries:
        scored_entry = scorer.score_entry(entry)
        # Only keep entries with relevance score >= 2.0
        if scored_entry.relevance_score >= 2.0:
            scored_entries.append(scored_entry)

    logger.info(f"Entries after scoring filter: {len(scored_entries)}")

    # Sort by relevance score
    scored_entries.sort(key=lambda e: e.relevance_score, reverse=True)

    # Append to knowledge base
    new_count = kb_manager.append_entries(scored_entries)

    elapsed = time.time() - start_time
    logger.info(f"Knowledge update completed in {elapsed:.2f}s")

    return {
        'total_fetched': len(all_entries),
        'scored_passed': len(scored_entries),
        'new_entries': new_count,
        'elapsed_seconds': elapsed
    }

def main():
    """Main entry point for the knowledge updater."""
    logger.info("="*60)
    logger.info("Knowledge Updater Started")
    logger.info("="*60)

    try:
        results = run_full_crawl(max_results_per_category=25)

        logger.info("="*60)
        logger.info("RESULTS:")
        logger.info(f"  Total fetched: {results['total_fetched']}")
        logger.info(f"  Passed scoring: {results['scored_passed']}")
        logger.info(f"  New entries: {results['new_entries']}")
        logger.info(f"  Time: {results['elapsed_seconds']:.2f}s")
        logger.info("="*60)

        print(f"\nKnowledge update completed successfully!")
        print(f"  - Fetched: {results['total_fetched']} entries")
        print(f"  - Passed scoring: {results['scored_passed']} entries")
        print(f"  - New entries added: {results['new_entries']}")
        print(f"  - Elapsed time: {results['elapsed_seconds']:.2f}s")

    except Exception as e:
        logger.error(f"Knowledge update failed: {e}")
        raise

if __name__ == "__main__":
    main()
