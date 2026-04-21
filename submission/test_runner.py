"""
Simple test runner for all three tasks.
Demonstrates end-to-end execution and generates output files.
"""

import sys
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent))

def main():
    print("="*70)
    print("🏥 PHYSICIAN REAL-TIME FEEDBACK SYSTEM - TEST RUNNER")
    print("="*70)
    
    # Task 1: LLM Extraction
    print("\n" + "="*70)
    print("TASK 1: LLM CLINICAL EXTRACTION")
    print("="*70)
    try:
        import task_1_extraction
        task_1_extraction.main()
    except Exception as e:
        print(f"❌ Task 1 failed: {e}")
        import traceback
        traceback.print_exc()
    
    # Task 2: Vector Retrieval
    print("\n" + "="*70)
    print("TASK 2: VECTOR RETRIEVAL FOR CLINICAL CONTEXT")
    print("="*70)
    try:
        import task_2_retrieval
        task_2_retrieval.main()
    except Exception as e:
        print(f"❌ Task 2 failed: {e}")
        import traceback
        traceback.print_exc()
    
    # Task 3: MCP Signal Detection
    print("\n" + "="*70)
    print("TASK 3: MCP SERVER + SIGNAL DETECTION")
    print("="*70)
    try:
        import task_3_signals
        task_3_signals.run_demo()
    except Exception as e:
        print(f"❌ Task 3 failed: {e}")
        import traceback
        traceback.print_exc()
    
    print("\n" + "="*70)
    print("✅ ALL TASKS COMPLETED")
    print("="*70)
    print("\n📁 Output files generated in ./output/")
    print("   • task_1_extraction_results.json")
    print("   • task_2_retrieval_results.json")
    print("   • task_3_signals_results.json")
    

if __name__ == "__main__":
    main()
