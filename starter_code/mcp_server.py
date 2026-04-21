"""
Starter code for Task 3: MCP Server + Signal Detection.

Build an MCP server exposing patient data tools, and a signal detection
pipeline that generates clinical alerts from transcript processing.

You may modify this file entirely or write your own from scratch.
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from datetime import datetime
from pathlib import Path
from typing import Any, Optional

DATA_DIR = Path(__file__).resolve().parent.parent / "data"


@dataclass
class ClinicalAlert:
    alert_type: str       # "threshold", "gap", "interaction", "trend"
    priority: str         # "critical", "warning", "info"
    title: str
    detail: str
    suggested_action: str


class PatientDataStore:
    """Load patient data from JSON files. Backs the MCP tools."""

    def __init__(self) -> None:
        self.histories = self._load("patient_histories.json")
        self.guidelines = self._load("clinical_guidelines.json")
        self.interactions = self._load("drug_interactions.json")

    def _load(self, filename: str) -> dict:
        with open(DATA_DIR / filename) as f:
            return json.load(f)

    def get_patient_summary(self, patient_id: str) -> dict:
        # TODO: Return demographics, diagnoses, current meds
        raise NotImplementedError

    def get_lab_history(self, patient_id: str, lab_name: str) -> list[dict]:
        # TODO: Return time-ordered lab values
        raise NotImplementedError

    def get_active_medications(self, patient_id: str) -> list[str]:
        # TODO: Return current medication list
        raise NotImplementedError

    def check_drug_interactions(self, medication_list: list[str]) -> list[dict]:
        # TODO: Check for applicable interactions
        raise NotImplementedError

    def check_overdue_labs(self, patient_id: str) -> list[dict]:
        # TODO: Identify overdue monitoring labs
        raise NotImplementedError

    def get_clinical_guideline(self, topic: str) -> dict:
        # TODO: Return relevant guideline
        raise NotImplementedError

    def get_risk_flags(self, patient_id: str) -> list[dict]:
        # TODO: Return active risk flags
        raise NotImplementedError


# TODO: Implement MCP server using the mcp package
# Example:
#   from mcp.server.fastmcp import FastMCP
#   mcp_server = FastMCP("hone-clinical")
#   @mcp_server.tool()
#   def get_patient_summary(patient_id: str) -> str: ...


class SignalDetector:
    """Detect clinical signals from transcript + patient data."""

    def __init__(self, data_store: PatientDataStore) -> None:
        self.data_store = data_store

    def process_chunk(self, chunk_text: str, patient_id: str) -> list[ClinicalAlert]:
        """Process a transcript chunk and return any alerts."""
        # TODO: Check thresholds, gaps, interactions, trends
        raise NotImplementedError


def run_demo() -> None:
    """Run end-to-end demo on transcript T001."""
    # TODO: Load transcript, process segment by segment, show alerts
    raise NotImplementedError


if __name__ == "__main__":
    run_demo()
