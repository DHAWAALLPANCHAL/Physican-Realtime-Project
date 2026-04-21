# Task 2: Vector Retrieval for Clinical Context

**Weight:** 25% | **Time guide:** ~45 minutes

## Objective

Build a vector store that enables semantic search over patient history,
clinical guidelines, and drug interactions. During a conversation, the
system retrieves relevant context for what is being discussed.

## What To Build

### 1. Document Indexing

Index these data files into a local vector store (ChromaDB recommended):

- **Patient encounter summaries** from `data/patient_histories.json` -- one
  document per encounter, written as a clinical narrative (not raw JSON)
- **Clinical guidelines** from `data/clinical_guidelines.json` -- one document
  per guideline
- **Drug interactions** from `data/drug_interactions.json` -- one document per
  interaction rule

Use a local embedding model (`all-MiniLM-L6-v2` via sentence-transformers) or
any API-based model.

### 2. Retrieval Queries

Implement these search functions:

1. **`search_patient_context(patient_id, query, top_k=3)`** -- search scoped
   to a specific patient's history
2. **`search_guidelines(query, top_k=3)`** -- search clinical guidelines
3. **`check_interactions(medication_list)`** -- find applicable drug interaction
   rules (use both exact name matching and semantic search)

### 3. Evaluation

Create at least 5 test queries with expected relevant documents, then report:
- Precision@3
- Whether the top result is relevant (MRR)
- Query latency (target: < 200ms)

## Deliverables

- `task_2_retrieval.py` with indexing, search functions, and evaluation
- Sample query results in `output/`

## What We Look For

- Documents are clinical narratives, not raw JSON dumps
- Patient-scoped search uses metadata filtering
- Drug interaction search combines exact matching + semantic search
- Evaluation queries with labeled relevance judgments
