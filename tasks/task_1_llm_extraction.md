# Task 1: LLM Clinical Extraction

**Weight:** 35% | **Time guide:** ~1 hour

## Objective

Extract structured clinical data from a physician-patient conversation transcript
using an LLM, then compare against a rule-based baseline.

## What To Build

### 1. LLM Extraction Prompt

Design a prompt that extracts from `data/transcript_segments.json`:

- **Labs discussed** -- values, flags (low/normal/high), context
- **Symptoms reported** -- current, improved, new
- **Medications discussed** -- added, continued, discontinued, with reasons
- **Clinical decisions** -- what was decided and why
- **Safety flags** -- any safety concerns mentioned
- **Follow-up plan** -- next visit, labs to retest, patient instructions

Output should be structured JSON. Define the schema clearly in your prompt.

### 2. Streaming Chunk Processing

Process the transcript segment-by-segment (simulating real-time):
- Maintain context across chunks
- Produce incremental extraction after each segment
- Compare: does chunk-by-chunk extraction match full-transcript extraction?

### 3. Rule-Based Baseline

Build a simple regex/keyword extractor for comparison:
- Extract lab values from conversational mentions ("your testosterone came back at 650")
- Extract medication names from the plan discussion
- Detect safety concerns from threshold keywords

### 4. Evaluation

Compare both extractors against `data/ground_truth_records.json`:

| Metric | What it measures |
|--------|-----------------|
| Lab extraction accuracy | Correct values and flags |
| Symptom recall | Did it catch all reported symptoms? |
| Medication accuracy | Correct products and change types |
| Safety flag recall | Did it catch all safety concerns? (most important) |

## Deliverables

- `task_1_extraction.py` with LLM extractor, rule-based baseline, and evaluation
- Extraction results in `output/`

## What We Look For

- Clear prompt with JSON schema and reference ranges
- Safety flag detection has highest priority
- Honest comparison between LLM and rule-based approaches
- If no API access: well-documented prompt + mock responses showing the pipeline
