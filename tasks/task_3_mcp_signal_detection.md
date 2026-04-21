# Task 3: MCP Server + Signal Detection

**Weight:** 40% | **Time guide:** ~1.5 hours

## Objective

Build an MCP server that exposes patient clinical data as tools, and a signal
detection pipeline that generates clinical alerts as the conversation unfolds.

## What To Build

### 1. MCP Server

Using the `mcp` Python package, implement a server with these tools:

| Tool | Input | Returns |
|------|-------|---------|
| `get_patient_summary` | patient_id | Demographics, diagnoses, current meds |
| `get_lab_history` | patient_id, lab_name | Time-ordered lab values with flags |
| `get_active_medications` | patient_id | Current medication list |
| `check_drug_interactions` | medication_list | Applicable interaction rules |
| `check_overdue_labs` | patient_id | Labs overdue for monitoring |
| `get_clinical_guideline` | topic | Relevant guideline text |
| `get_risk_flags` | patient_id | Active risk flags |

Tools should load data from the provided JSON files and return structured JSON.

### 2. Signal Detection

Process the transcript segment-by-segment and generate alerts:

- **Threshold signals** -- lab values approaching or exceeding safety limits
- **Gap signals** -- important topics NOT discussed but should have been
  (e.g., hematocrit baseline before starting testosterone)
- **Interaction signals** -- medication plan conflicts with interaction rules
- **Trend signals** -- concerning patterns (e.g., cholesterol rising with family history)

Alert format:
```python
@dataclass
class ClinicalAlert:
    alert_type: str       # "threshold", "gap", "interaction", "trend"
    priority: str         # "critical", "warning", "info"
    title: str
    detail: str
    suggested_action: str
```

### 3. End-to-End Demo

Run the full pipeline on transcript T001:
- Feed segments one at a time
- For each segment: show which tools were called, what signals were detected
- At the end: summary of all alerts generated

## Deliverables

- `task_3_signals.py` with MCP server, signal detector, and demo script
- Alert output in `output/`

## What We Look For

- MCP tools return clinically meaningful data (not just raw file contents)
- Signal detection catches the key alerts (especially safety flags)
- Gap detection works (alerting on things NOT discussed)
- Alert priorities are clinically sound (safety > everything)
- Demo runs end-to-end and produces interpretable output
