# Senior Data Scientist Assessment: Physician Real-Time Feedback

## Context

Longevity OS is Hone Health's clinical decision-support platform for hormone optimization
and longevity medicine. The **Physician Real-Time Feedback** system is an intelligent
encounter layer that augments physician-patient interactions with live AI assistance:
extracting structured data from conversations, surfacing relevant clinical context,
and detecting safety signals in real time.

---

## Assessment Overview

This is a **3-4 hour** timed assessment. You will build core components of the
Physician Real-Time Feedback system using a de-identified clinical conversation
transcript.

**Use of AI tools (Copilot, ChatGPT, Claude, Cursor, etc.) is allowed and encouraged.**
We evaluate your ability to direct AI effectively, validate output, and make sound
design decisions -- not whether you can type code from memory.

**Structure:**

| Task                       | Focus                                                              | Weight | Time Guide |
| -------------------------- | ------------------------------------------------------------------ | ------ | ---------- |
| 1. LLM Clinical Extraction | Extract structured data from transcript, compare LLM vs rule-based | 35%    | ~1 hour    |
| 2. Vector Retrieval        | Build a vector store for clinical context search                   | 25%    | ~45 min    |
| 3. MCP Signal Detection    | Build MCP server tools + real-time clinical alerting               | 40%    | ~1.5 hours |

All three tasks are required. They build on each other: Task 1 extracts data,
Task 2 enables context retrieval, Task 3 detects signals using both.

---

## Data Provided

| File                             | Description                                                                                        |
| -------------------------------- | -------------------------------------------------------------------------------------------------- |
| `data/transcript_segments.json`  | De-identified physician-patient conversation transcript with speaker labels and streaming segments |
| `data/patient_histories.json`    | Prior encounter summaries, labs, and medications for the transcript patients                       |
| `data/clinical_guidelines.json`  | HRT monitoring guidelines, safety thresholds, follow-up protocols                                  |
| `data/drug_interactions.json`    | Drug interaction rules for hormone therapy medications                                             |
| `data/ground_truth_records.json` | Ground truth structured extraction for evaluation                                                  |

---

## Setup

```bash
pip install -r starter_code/requirements.txt
```

---

## Deliverables

Submit a single folder with:

```
submission/
  task_1_extraction.py     # LLM extraction + rule-based baseline + evaluation
  task_2_retrieval.py      # vector store indexing + retrieval queries
  task_3_signals.py        # MCP server tools + signal detection + demo
  writeup.md               # 1 page: key decisions, results, what you'd do differently
  output/                  # extraction results, retrieval metrics, signal alerts
```

Keep it lean. One file per task is fine. We value working code over documentation volume.

---

## Evaluation Criteria

| Criterion                                                                 | Weight |
| ------------------------------------------------------------------------- | ------ |
| Technical correctness (does it work?)                                     | 35%    |
| LLM/NLP methodology (prompt design, retrieval quality, tool architecture) | 30%    |
| Code quality (readable, typed, well-structured)                           | 20%    |
| Decision-making (write-up: tradeoffs, limitations, what you'd change)     | 15%    |

---

## Notes

- **AI use is expected.** We will ask you about your code in a follow-up interview.
  You should understand every line and be able to explain your choices.
- You may use any LLM API (OpenAI, Anthropic, etc.). If you do not have API access,
  document your prompt design and implement a mock that demonstrates the pipeline.
- For the vector database, use a local solution (ChromaDB recommended). No cloud
  infra required.
- For MCP, implement a working server using the `mcp` Python package. A simple
  test harness is fine for the demo.
- Focus on getting all three tasks working end-to-end rather than perfecting one.
