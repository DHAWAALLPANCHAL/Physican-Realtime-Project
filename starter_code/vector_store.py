"""
Starter code for Task 2: Vector Retrieval for Clinical Context.

Build a vector store for semantic search over patient history,
clinical guidelines, and drug interactions.

You may modify this file entirely or write your own from scratch.
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


@dataclass
class RetrievalResult:
    document_id: str
    content: str
    metadata: dict[str, Any]
    similarity_score: float


class DocumentBuilder:
    """Build indexable documents from clinical data files."""

    def __init__(self) -> None:
        self.histories = self._load("patient_histories.json")
        self.guidelines = self._load("clinical_guidelines.json")
        self.interactions = self._load("drug_interactions.json")

    def _load(self, filename: str) -> dict:
        with open(DATA_DIR / filename) as f:
            return json.load(f)

    def build_all(self) -> list[dict]:
        """Build all document types. Each doc has: id, content, metadata."""
        # TODO: Create narrative documents from each data source
        raise NotImplementedError


class ClinicalVectorStore:
    """Vector store for clinical context retrieval."""

    def __init__(self) -> None:
        # TODO: Initialize ChromaDB + embedding model
        raise NotImplementedError

    def index_documents(self, documents: list[dict]) -> None:
        # TODO: Embed and store documents
        raise NotImplementedError

    def search_patient_context(self, patient_id: str, query: str, top_k: int = 3) -> list[RetrievalResult]:
        # TODO: Patient-scoped semantic search
        raise NotImplementedError

    def search_guidelines(self, query: str, top_k: int = 3) -> list[RetrievalResult]:
        # TODO: Guideline search
        raise NotImplementedError

    def check_interactions(self, medication_list: list[str]) -> list[RetrievalResult]:
        # TODO: Hybrid exact + semantic drug interaction search
        raise NotImplementedError


if __name__ == "__main__":
    builder = DocumentBuilder()
    docs = builder.build_all()
    print(f"Built {len(docs)} documents")
    # TODO: Index, run sample queries, evaluate
