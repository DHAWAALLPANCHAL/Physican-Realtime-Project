# Submission: Physician Real-Time Feedback System

## Overview

Complete implementation of clinical decision-support pipeline with three core components:

- **Task 1**: LLM-based clinical extraction + rule-based baseline
- **Task 2**: Vector retrieval system for semantic search over clinical data
- **Task 3**: MCP server with real-time signal detection

All tasks use **Ollama for embeddings** (no API keys required).

---

## Project Structure

```
submission/
├── task_1_extraction.py       # LLM extraction + rule-based baseline + evaluation
├── task_2_retrieval.py        # Vector store indexing + semantic search
├── task_3_signals.py          # MCP server + signal detection pipeline
├── test_runner.py             # Execute all tasks end-to-end
├── writeup.md                 # Technical writeup with decisions & trade-offs
└── output/                    # Generated results
    ├── task_1_extraction_results.json
    ├── task_2_retrieval_results.json
    └── task_3_signals_results.json
```

---

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

**Required packages**:

- `numpy>=1.24` - Numerical computations & embeddings
- `chromadb>=0.5` - Vector database (optional, will work without)
- `jsonschema>=4.20` - JSON schema validation
- `pydantic>=2.5` - Data validation
- `tqdm>=4.66` - Progress bars

**Optional for full API support**:

- `openai>=1.10` - For OpenAI LLM API (if using ChatGPT/GPT-4)
- `mcp>=1.0` - For official MCP server (not required for this implementation)

### 2. Install Ollama (Local Embeddings & LLM)

Download and install from https://ollama.ai

**Pull the recommended models**:

```bash
ollama pull nomic-embed-text      # Embeddings (137M)
ollama pull llama3                # LLM inference (8B)
```

Alternative embedding models:

```bash
ollama pull mxbai-embed-large     # Larger embeddings (334M)
ollama pull all-minilm            # Smaller embeddings (23M)
```

**Start Ollama server**:

```bash
ollama serve
```

Server will be available at `http://localhost:11434`

---

## Quick Start

### Run All Tasks

```bash
python test_runner.py
```

This will:

1. Extract structured data from T001 transcript
2. Index clinical documents and run retrieval queries
3. Process transcript segment-by-segment with signal detection
4. Generate JSON results in `output/`

### Run Individual Tasks

```bash
# Task 1: Extraction
python task_1_extraction.py

# Task 2: Retrieval
python task_2_retrieval.py

# Task 3: Signal Detection
python task_3_signals.py
```

---

## Key Features

### Task 1: Clinical Extraction

**LLM-based extraction**:

- Structured JSON prompt with schema
- Full transcript extraction
- Segment-by-segment streaming with context accumulation
- Temperature=0.1 for deterministic output

**Rule-based baseline**:

- Regex patterns for lab values
- Keyword matching for symptoms/medications
- Safety keyword detection
- Honest comparison with LLM approach

**Evaluation**:

- Per-category metrics: Precision, Recall, F1
- Categories: Labs, Symptoms, Medications, Safety Flags

**Output**:

- Extracted data in JSON format
- Comparison metrics (LLM vs rule-based)
- Chunk-by-chunk extraction results

### Task 2: Vector Retrieval

**Document indexing**:

- Patient encounter narratives (not raw JSON)
- Clinical guidelines with evidence levels
- Drug interactions with severity and monitoring

**Search functions**:

- `search_patient_context()` - Patient-scoped search
- `search_guidelines()` - Guideline search
- `check_interactions()` - Hybrid exact + semantic matching

**Evaluation**:

- Mean Reciprocal Rank (MRR)
- Precision@3
- Query latency (<200ms target)
- Test queries with labeled relevance

**Embeddings**:

- Ollama: `nomic-embed-text` (384-dim)
- Fallback: Mock embeddings for testing without Ollama

### Task 3: MCP Signal Detection

**MCP Tools** (7 available):

1. `get_patient_summary` - Demographics, diagnoses, medications
2. `get_lab_history` - Time-ordered lab values
3. `get_active_medications` - Current medication list
4. `check_drug_interactions` - Drug-drug conflict detection
5. `check_overdue_labs` - Labs overdue for monitoring
6. `get_clinical_guideline` - Relevant guideline lookup
7. `get_risk_flags` - Active patient risk flags

**Signal Detection**:

- **Threshold signals**: Lab values violating safety limits
- **Gap signals**: Important topics not discussed
- **Interaction signals**: Medication conflicts
- **Trend signals**: Concerning lab patterns

**Alert Types**:

- Priority levels: CRITICAL, WARNING, INFO
- Per-alert: type, title, detail, suggested action, timestamp

**Streaming**:

- Process transcript segment-by-segment
- Track which tools called per segment
- Cumulative alert generation
- Patient risk assessment summary

---

## Configuration

### Ollama Settings

**Default configuration** (in each task file):

```python
client = OllamaClient(
    base_url="http://localhost:11434",
    model="llama3"            # for LLM
)

embedder = OllamaEmbedder(
    base_url="http://localhost:11434",
    model="nomic-embed-text"  # for embeddings
)
```

**Change Ollama host**:

```python
# Task 1
client = OllamaClient(base_url="http://your-host:11434", model="llama3")

# Task 2
embedder = OllamaEmbedder(base_url="http://your-host:11434", model="nomic-embed-text")
```

### Fallback Mode (No Ollama)

All tasks gracefully degrade when Ollama unavailable:

- **Task 1**: Uses mock extraction with ground-truth-like results
- **Task 2**: Uses deterministic pseudo-embeddings (hash-based)
- **Task 3**: Still runs signal detection without embeddings

This allows pipeline testing without infrastructure.

---

## Output Files

### task_1_extraction_results.json

```json
{
  "timestamp": "...",
  "transcript_id": "T001",
  "extraction_methods": {
    "llm": {
      "model": "ollama_llama3",
      "result": {
        /* extracted data */
      },
      "metrics": {
        /* precision/recall/f1 */
      }
    },
    "rule_based": {
      "result": {
        /* extracted data */
      },
      "metrics": {
        /* metrics */
      }
    }
  },
  "chunk_processing": {
    /* segment-by-segment results */
  },
  "comparison": {
    /* agreement rates */
  }
}
```

### task_2_retrieval_results.json

```json
{
  "test_queries": [
    {
      "query": "...",
      "results": [
        { "document_id": "...", "similarity_score": 0.95, "is_relevant": true }
      ],
      "mrr": 1.0,
      "precision_at_3": 1.0,
      "latency_ms": 45.2
    }
  ],
  "summary": {
    "mean_mrr": 0.75,
    "mean_precision_at_3": 0.85,
    "mean_latency_ms": 42.5,
    "total_documents_indexed": 14
  }
}
```

### task_3_signals_results.json

```json
{
  "timestamp": "...",
  "transcript_id": "T001",
  "patient_id": "P201",
  "total_alerts": 12,
  "critical_count": 1,
  "warning_count": 7,
  "info_count": 4,
  "segment_processing": [
    /* per-segment results */
  ],
  "all_alerts": [
    /* alert list with full details */
  ],
  "patient_context": {
    /* patient summary */
  },
  "risk_assessment": {
    /* flags, interactions, overdue labs */
  }
}
```

---

## Data Sources

All data provided in `../data/`:

- `transcript_segments.json` - Physician-patient conversation (T001)
- `patient_histories.json` - Patient encounter histories (P201, P202, P203)
- `clinical_guidelines.json` - 9 clinical guidelines (testosterone, hematocrit, progesterone, etc.)
- `drug_interactions.json` - 10 documented drug interactions
- `ground_truth_records.json` - Ground truth extraction for T001

---

## Technical Highlights

### Why Ollama?

- ✅ No API keys required
- ✅ Local privacy (data never leaves your machine)
- ✅ Low latency
- ✅ Works offline
- ✅ Easy to swap for cloud LLMs

### Architecture Design

- **Modular**: Each task independent but can compose
- **Fallback-tolerant**: Works without Ollama (mock mode)
- **Extensible**: Easy to add new signal types, guidelines, etc.
- **Streaming-ready**: Processes text segment-by-segment
- **Type-hinted**: Full Python type hints for IDE support

### Safety-First Evaluation

- Safety flag detection prioritized
- Dual extraction methods for validation
- Threshold-based alerts with clinical reasoning
- Priority-based alert escalation

---

## Performance Expectations

### Task 1 (Extraction)

- Full transcript: ~3-5 seconds (depends on Ollama model size)
- Streaming: 100-200ms per segment
- Mock mode: <100ms total

### Task 2 (Retrieval)

- Indexing 14 documents: ~1 second
- Per-query: <50ms
- Total evaluation (5 queries): <500ms

### Task 3 (Signal Detection)

- Per segment: <100ms
- Full transcript (6 segments): ~600ms
- With all tools called: ~1-2 seconds

**Total end-to-end**: ~5-10 seconds on modest hardware

---

## Extending the System

### Add New Signal Types

```python
# In task_3_signals.py, SignalDetector class
def _check_new_signals(self, text: str, patient_id: str) -> list[ClinicalAlert]:
    alerts = []
    # Add logic here
    return alerts

# Call in process_chunk()
new_alerts = self._check_new_signals(chunk_text, patient_id)
alerts.extend(new_alerts)
```

### Add New MCP Tools

```python
# In task_3_signals.py, SimpleMCPServer class
def _build_tools(self):
    tools = super()._build_tools()
    tools['new_tool'] = {
        'description': '...',
        'parameters': {...}
    }
    return tools

def execute_tool(self, tool_name, **params):
    if tool_name == 'new_tool':
        return self.data_store.new_tool_method(**params)
    ...
```

### Integrate with Different LLMs

```python
# Replace OllamaClient with your LLM client
class OpenAIClient:
    def generate(self, prompt, temperature=0.3):
        import openai
        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": prompt}],
            temperature=temperature
        )
        return response.choices[0].message.content

# Use in task_1_extraction.py
extractor = LLMExtractor(use_mock=False)
extractor.client = OpenAIClient()
```

---

## Troubleshooting

### Ollama not available

```
⚠️  Ollama not available. Will use mock extraction.
```

**Solution**: Start Ollama server (`ollama serve`) or install from https://ollama.ai

### Model not found

```
Error: model 'llama3' not found
```

**Solution**: Pull the model (`ollama pull llama3`)

### Port already in use

```
Error: [Errno 48] Address already in use
```

**Solution**: Ollama already running, or change port in code

### Memory issues with large transcripts

**Solution**: Reduce context window or use a smaller model (`all-minilm` vs. `mxbai-embed-large`)

---

## Contact & Support

For questions or issues:

1. Check the `writeup.md` for design decisions
2. Review task docstrings and comments
3. Refer to data schema in JSON files

---

## License

This is an assessment submission for Hone Health. All code and documentation provided as-is for evaluation purposes.
