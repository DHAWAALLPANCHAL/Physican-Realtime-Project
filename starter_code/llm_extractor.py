"""
Starter code for Task 1: LLM Clinical Extraction.

Extract structured clinical data from a conversation transcript using
an LLM, with streaming chunk support and a rule-based baseline.

You may modify this file entirely or write your own from scratch.
"""

from __future__ import annotations

import json
import re
from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Optional

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


@dataclass
class ExtractionResult:
    labs_discussed: dict[str, dict[str, Any]] = field(default_factory=dict)
    symptoms_reported: dict[str, list[str]] = field(default_factory=dict)
    medications_discussed: dict[str, list[dict]] = field(default_factory=dict)
    clinical_decisions: list[dict[str, str]] = field(default_factory=list)
    safety_flags: list[dict[str, Any]] = field(default_factory=list)
    follow_up_plan: dict[str, Any] = field(default_factory=dict)


class LLMExtractor:
    """Extract structured clinical data using an LLM."""

    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4o") -> None:
        self.model = model
        # TODO: Initialize API client (or mock if no key)

    def extract_full(self, transcript_text: str) -> ExtractionResult:
        """Extract from a complete transcript."""
        # TODO: Build prompt with JSON schema, call LLM, parse response
        raise NotImplementedError

    def extract_chunk(self, chunk_text: str, chunk_index: int) -> ExtractionResult:
        """Extract from a single transcript chunk (streaming mode)."""
        # TODO: Maintain context across chunks, merge results
        raise NotImplementedError


class RuleBasedExtractor:
    """Extract using regex and keyword matching. Baseline for comparison."""

    def extract(self, transcript_text: str) -> ExtractionResult:
        # TODO: Regex for lab values, keyword matching for symptoms/meds
        raise NotImplementedError


def evaluate_extraction(predicted: ExtractionResult, ground_truth: dict) -> dict:
    """Compare extraction against ground truth. Return per-category metrics."""
    # TODO: Compute accuracy, recall, precision per category
    raise NotImplementedError


if __name__ == "__main__":
    with open(DATA_DIR / "transcript_segments.json") as f:
        data = json.load(f)
    print(f"Loaded {len(data['transcripts'])} transcript(s)")
    # TODO: Run both extractors, evaluate, compare
