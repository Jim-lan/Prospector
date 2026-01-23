import sys
import os
import time
import sqlite3

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

from skills.cartographer.scripts.explorer import propose_implicit_relationships
from core.knowledge_engine import KnowledgeEngine

def setup_db(path):
    if os.path.exists(path):
        os.remove(path)
    conn = sqlite3.connect(path)
    # Create enough tables to make the scan measurable
    for i in range(20):
        conn.execute(f"CREATE TABLE Table_{i} (id INTEGER PRIMARY KEY, foreign_ref_{i} INTEGER)")
    conn.commit()
    conn.close()

def clean_knowledge(path):
    if os.path.exists("knowledge.db"):
        os.remove("knowledge.db")

def run_demo():
    db_path = "tests/data/speed_test.db"
    
    # 1. Setup
    print("--- SETUP: Generating Schema (20 Tables) ---")
    os.makedirs("tests/data", exist_ok=True)
    setup_db(db_path)
    clean_knowledge(db_path)
    
    # 2. Cold Run
    print("\n--- RUN 1: Cold Scan (No Knowledge) ---")
    start = time.time()
    results = propose_implicit_relationships(db_path)
    cold_time = time.time() - start
    print(f"Result Count: {len(results)}")
    print(f"Time Taken: {cold_time:.4f}s")
    
    # 3. Warm Run
    print("\n--- RUN 2: Warm Scan (with Knowledge) ---")
    start = time.time()
    results = propose_implicit_relationships(db_path)
    warm_time = time.time() - start
    print(f"Result Count: {len(results)} (Status: {results[0]['status'] if results else 'None'})")
    print(f"Time Taken: {warm_time:.4f}s")
    
    # 4. Summary
    speedup = cold_time / warm_time if warm_time > 0 else 0
    print(f"\n--- VERIFICATION OUTPUT ---")
    print(f"Speedup Factor: {speedup:.1f}x")
    if warm_time < 0.1:
        print("PASS: Warm scan was instant (<0.1s). The 'Doorman' is working.")
    else:
        print("FAIL: Warm scan took too long.")

if __name__ == "__main__":
    run_demo()
