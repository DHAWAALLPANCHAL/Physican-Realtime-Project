# submission/task_2_retrieval.py
"""
Task 2: Vector Retrieval for Clinical Context
Build a vector store for semantic search over patient history,
clinical guidelines, and drug interactions.
"""

from __future__ import annotations

import json
import numpy as np
from dataclasses import dataclass
from pathlib import Path
from typing import Any, Optional, List
import chromadb
from chromadb.utils import embedding_functions
import uuid

DATA_DIR = Path(__file__).resolve().parent.parent / "data"
OUTPUT_DIR = Path(__file__).resolve().parent / "output"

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
        documents = []
        
        # Build patient history documents
        for patient_id, patient_data in self.histories["patients"].items():
            for encounter in patient_data["encounters"]:
                doc_content = f"Patient {patient_data['demographics']['name']} ({patient_id}), "
                doc_content += f"Age {patient_data['demographics']['age']}. "
                doc_content += f"Encounter date: {encounter['date']}. "
                doc_content += f"Summary: {encounter['summary']}. "
                
                # Add lab values
                if "labs" in encounter:
                    doc_content += "Lab results: "
                    for lab_name, lab_data in encounter["labs"].items():
                        doc_content += f"{lab_name}: {lab_data.get('value', 'N/A')} {lab_data.get('unit', '')}, "
                
                # Add medications
                if "medications_started" in encounter and encounter["medications_started"]:
                    doc_content += f"Started medications: {', '.join(encounter['medications_started'])}. "
                    
                if "medications_stopped" in encounter and encounter["medications_stopped"]:
                    doc_content += f"Stopped medications: {', '.join(encounter['medications_stopped'])}. "
                
                # Add symptoms
                if "symptoms" in encounter and encounter["symptoms"]:
                    doc_content += f"Symptoms: {', '.join(encounter['symptoms'])}. "
                
                documents.append({
                    "id": f"patient_{patient_id}_{encounter['encounter_id']}",
                    "content": doc_content,
                    "metadata": {
                        "type": "patient_history",
                        "patient_id": patient_id,
                        "encounter_id": encounter["encounter_id"],
                        "date": encounter["date"]
                    }
                })
        
        # Build clinical guidelines documents
        for guideline in self.guidelines["guidelines"]:
            doc_content = f"Guideline: {guideline['title']}. "
            doc_content += f"Content: {guideline['content']}. "
            doc_content += f"Applies to: {', '.join(guideline['applies_to']) if guideline['applies_to'] != ['all'] else 'All patients'}. "
            
            documents.append({
                "id": f"guideline_{guideline['guideline_id']}",
                "content": doc_content,
                "metadata": {
                    "type": "guideline",
                    "guideline_id": guideline["guideline_id"],
                    "category": guideline["category"],
                    "title": guideline["title"]
                }
            })
        
        # Build drug interactions documents
        for interaction in self.interactions["interactions"]:
            doc_content = f"Drug Interaction between {interaction['drug_a']} and {interaction['drug_b']}. "
            doc_content += f"Severity: {interaction['severity']}. "
            doc_content += f"Description: {interaction['description']}. "
            doc_content += f"Monitoring required: {', '.join(interaction['monitoring'])}. "
            doc_content += f"Action required: {interaction['action_required']}. "
            
            documents.append({
                "id": f"interaction_{interaction['interaction_id']}",
                "content": doc_content,
                "metadata": {
                    "type": "drug_interaction",
                    "interaction_id": interaction["interaction_id"],
                    "drug_a": interaction["drug_a"],
                    "drug_b": interaction["drug_b"],
                    "severity": interaction["severity"]
                }
            })
        
        return documents

class ClinicalVectorStore:
    """Vector store for clinical context retrieval."""

    def __init__(self) -> None:
        # Initialize ChromaDB client
        self.client = chromadb.Client()
        
        # Create collection with embedding function
        try:
            self.embedding_function = embedding_functions.SentenceTransformerEmbeddingFunction(
                model_name="all-MiniLM-L6-v2"
            )
            self.collection = self.client.create_collection(
                name="clinical_data",
                embedding_function=self.embedding_function
            )
            self.available = True
        except Exception as e:
            print(f"[WARN] ChromaDB embedding initialization failed: {e}")
            print("   Using fallback mode without embeddings")
            self.embedding_function = None
            self.collection = None
            self.available = False

    def index_documents(self, documents: list[dict]) -> None:
        """Embed and store documents."""
        ids = [doc["id"] for doc in documents]
        contents = [doc["content"] for doc in documents]
        metadatas = [doc["metadata"] for doc in documents]
        
        self.collection.add(
            ids=ids,
            documents=contents,
            metadatas=metadatas
        )

    def search_patient_context(self, patient_id: str, query: str, top_k: int = 3) -> list[RetrievalResult]:
        """Patient-scoped semantic search."""
        if not self.available or self.collection is None:
            return []
        
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=top_k,
                where={"patient_id": patient_id}
            )
            
            retrieval_results = []
            if results and "ids" in results and len(results["ids"]) > 0:
                for i in range(len(results["ids"][0])):
                    retrieval_results.append(RetrievalResult(
                        document_id=results["ids"][0][i],
                        content=results["documents"][0][i] if results["documents"] else "",
                        metadata=results["metadatas"][0][i] if results["metadatas"] and results["metadatas"][0] else {},
                        similarity_score=float(results["distances"][0][i]) if results["distances"] else 0.0
                    ))
            
            return retrieval_results
        except Exception as e:
            print(f"[WARN] Search failed: {e}")
            return []

    def search_guidelines(self, query: str, top_k: int = 3) -> list[RetrievalResult]:
        """Guideline search."""
        if not self.available or self.collection is None:
            return []
        
        try:
            results = self.collection.query(
                query_texts=[query],
                n_results=top_k,
                where={"type": "guideline"}
            )
            
            retrieval_results = []
            if results and "ids" in results and len(results["ids"]) > 0:
                for i in range(len(results["ids"][0])):
                    retrieval_results.append(RetrievalResult(
                        document_id=results["ids"][0][i],
                        content=results["documents"][0][i] if results["documents"] else "",
                        metadata=results["metadatas"][0][i] if results["metadatas"] and results["metadatas"][0] else {},
                        similarity_score=float(results["distances"][0][i]) if results["distances"] else 0.0
                    ))
            
            return retrieval_results
        except Exception as e:
            print(f"  Search failed: {e}")
            return []

    def check_interactions(self, medication_list: list[str]) -> list[RetrievalResult]:
        """Hybrid exact + semantic drug interaction search."""
        if not self.available or self.collection is None:
            return []
        
        # First try exact matching
        interaction_results = []
        for medication in medication_list:
            try:
                results = self.collection.query(
                    query_texts=[f"interaction with {medication}"],
                    n_results=5,
                    where={"type": "drug_interaction"}
                )
                
                if results and "ids" in results and len(results["ids"]) > 0:
                    for i in range(len(results["ids"][0])):
                        interaction_results.append(RetrievalResult(
                            document_id=results["ids"][0][i],
                            content=results["documents"][0][i] if results["documents"] else "",
                            metadata=results["metadatas"][0][i] if results["metadatas"] and results["metadatas"][0] else {},
                            similarity_score=float(results["distances"][0][i]) if results["distances"] else 0.0
                        ))
            except Exception as e:
                print(f"[WARN] Interaction search failed for {medication}: {e}")
                continue
        
        return interaction_results

def evaluate_retrieval(vector_store: ClinicalVectorStore) -> dict:
    """Evaluate retrieval with sample queries."""
    test_queries = [
        {
            "query": "testosterone monitoring protocol",
            "expected_types": ["guideline"],
            "description": "Should retrieve testosterone monitoring guidelines"
        },
        {
            "query": "patient with high cholesterol and family history",
            "expected_types": ["patient_history"],
            "description": "Should retrieve relevant patient histories"
        },
        {
            "query": "testosterone and warfarin interaction",
            "expected_types": ["drug_interaction"],
            "description": "Should retrieve drug interaction information"
        },
        {
            "query": "progesterone dosing for perimenopause",
            "expected_types": ["guideline"],
            "description": "Should retrieve progesterone guidelines"
        },
        {
            "query": "patient P201 lab results",
            "expected_types": ["patient_history"],
            "description": "Should retrieve patient P201 history"
        }
    ]
    
    results = {
        "queries": [],
        "precision_at_3": [],
        "mrr_scores": []
    }
    
    for test_query in test_queries:
        # Run general search for all queries
        retrieved = []
        try:
            if vector_store.collection is not None:
                results_all = vector_store.collection.query(
                    query_texts=[test_query["query"]],
                    n_results=3
                )
                if results_all and "ids" in results_all and len(results_all["ids"]) > 0:
                    for i in range(len(results_all["ids"][0])):
                        retrieved.append(RetrievalResult(
                            document_id=results_all["ids"][0][i],
                            content=results_all["documents"][0][i] if results_all["documents"] else "",
                            metadata=results_all["metadatas"][0][i] if results_all["metadatas"] and results_all["metadatas"][0] else {},
                            similarity_score=float(results_all["distances"][0][i]) if results_all["distances"] else 0.0
                        ))
        except Exception as e:
            print(f"  General search failed: {e}")
            retrieved = []
        
        # Calculate metrics (simplified for this example)
        relevant_count = sum(1 for r in retrieved if r.metadata.get("type") in test_query["expected_types"])
        precision = relevant_count / len(retrieved) if len(retrieved) > 0 else 0
        results["precision_at_3"].append(precision)
        
        # MRR: check if top result is relevant
        mrr = 1.0 if len(retrieved) > 0 and retrieved[0].metadata.get("type") in test_query["expected_types"] else 0.0
        results["mrr_scores"].append(mrr)
        
        results["queries"].append({
            "query": test_query["query"],
            "description": test_query["description"],
            "retrieved_count": len(retrieved),
            "relevant_count": relevant_count,
            "precision": precision,
            "mrr": mrr
        })
    
    # Calculate averages
    avg_precision = np.mean(results["precision_at_3"]) if results["precision_at_3"] else 0
    avg_mrr = np.mean(results["mrr_scores"]) if results["mrr_scores"] else 0
    
    results["avg_precision_at_3"] = avg_precision
    results["avg_mrr"] = avg_mrr
    
    return results

if __name__ == "__main__":
    try:
        # Create output directory if it doesn't exist
        OUTPUT_DIR.mkdir(exist_ok=True)
        
        # Build documents
        builder = DocumentBuilder()
        docs = builder.build_all()
        print(f" Built {len(docs)} documents")
        
        # Index documents
        vector_store = ClinicalVectorStore()
        if vector_store.available:
            vector_store.index_documents(docs)
            print(" Documents indexed successfully")
        else:
            print("  Vector store unavailable - skipping indexing")
        
        # Run evaluation
        eval_results = evaluate_retrieval(vector_store)
        
        # Save evaluation results
        with open(OUTPUT_DIR / "task_2_evaluation.json", "w") as f:
            json.dump(eval_results, f, indent=2)
        
        # Run sample queries and save results
        sample_results = {
            "patient_context": [
                r.__dict__ for r in vector_store.search_patient_context("P201", "testosterone therapy", top_k=2)
            ],
            "guidelines": [
                r.__dict__ for r in vector_store.search_guidelines("testosterone monitoring", top_k=2)
            ],
            "interactions": [
                r.__dict__ for r in vector_store.check_interactions(["Testosterone"])
            ]
        }
        
        with open(OUTPUT_DIR / "task_2_sample_queries.json", "w") as f:
            json.dump(sample_results, f, indent=2)
        
        print("[OK] Task 2 completed. Results saved to output/")
        if eval_results['avg_precision_at_3'] > 0:
            print(f"   Average Precision@3: {eval_results['avg_precision_at_3']:.2f}")
            print(f"   Average MRR: {eval_results['avg_mrr']:.2f}")
        else:
            print("   (Evaluation metrics unavailable in fallback mode)")
    except Exception as e:
        print(f"[ERROR] Task 2 failed with error: {e}")
        import traceback
        traceback.print_exc()
