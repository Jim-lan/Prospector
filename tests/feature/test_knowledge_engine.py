import sys
import os
import unittest
import shutil
import sqlite3
import time

s_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '../../'))
sys.path.append(s_path)

from core.knowledge_engine import KnowledgeEngine
from skills.cartographer.scripts.explorer import propose_implicit_relationships

class TestKnowledgeEngine(unittest.TestCase):
    
    def setUp(self):
        # Setup temp DBs
        self.test_db = os.path.abspath("tests/data/knowledge_test.db")
        self.knowledge_db = os.path.abspath("knowledge.db")
        
        # Clean start
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        if os.path.exists(self.knowledge_db):
            os.remove(self.knowledge_db)
            
        # Create a Mock Northwind DB for testing
        conn = sqlite3.connect(self.test_db)
        
        # Parent Table: Shippers
        conn.execute("CREATE TABLE Shippers (ShipperID INTEGER PRIMARY KEY, CompanyName TEXT)")
        conn.execute("INSERT INTO Shippers VALUES (1, 'Speedy Express')")
        conn.execute("INSERT INTO Shippers VALUES (2, 'United Package')")
        
        # Child Table: Orders (with implicit FK ShipVia)
        conn.execute("CREATE TABLE Orders (OrderID INTEGER, ShipVia INTEGER, Freight REAL)")
        conn.execute("INSERT INTO Orders VALUES (101, 1, 10.0)") # Valid Match
        conn.execute("INSERT INTO Orders VALUES (102, 2, 20.0)") # Valid Match
        conn.commit()
        conn.close()

    def tearDown(self):
        if os.path.exists(self.test_db):
            os.remove(self.test_db)
        if os.path.exists(self.knowledge_db):
            os.remove(self.knowledge_db)

    def test_incremental_scanning(self):
        print("\n--- TEST: Incremental Scanning ---")
        
        # 1. First Run (Cold Start)
        print("1. Cold Start Run...")
        start_time = time.time()
        results_1 = propose_implicit_relationships(self.test_db)
        duration_1 = time.time() - start_time
        
        self.assertTrue(len(results_1) > 0, "Should find relationships")
        
        # Verify persistence
        engine = KnowledgeEngine()
        resource_id = os.path.abspath(self.test_db)
        state = engine.get_resource_state(resource_id)
        self.assertIsNotNone(state, "State should be saved")
        findings = engine.get_findings(resource_id)
        self.assertTrue(len(findings) > 0, "Findings should be persisted")
        
        # 2. Second Run (Warm Cache)
        print("2. Warm Cache Run...")
        start_time = time.time()
        results_2 = propose_implicit_relationships(self.test_db)
        duration_2 = time.time() - start_time
        
        # Logic: Cache run should be instant-ish, but mainly we check the result status
        # Note: In our implementation, we mark cached results as "CACHED" or implicit.
        # But 'propose_implicit_relationships' returns the list.
        # Let's check if the result structure implies cache (we added a transform step in explorer.py)
        
        # Check logs or side effects? 
        # Actually, let's modify the test to specifically look for the "status": "CACHED" we added.
        
        is_cached = any(r.get("status") == "CACHED" for r in results_2)
        self.assertTrue(is_cached, "Second run should return CACHED status")
        
        # 3. Schema Change (Invalidate Cache)
        print("3. Schema Change Run...")
        conn = sqlite3.connect(self.test_db)
        conn.execute("CREATE TABLE NewTable (id INTEGER)")
        conn.commit()
        conn.close()
        
        results_3 = propose_implicit_relationships(self.test_db)
        is_cached_3 = any(r.get("status") == "CACHED" for r in results_3)
        self.assertFalse(is_cached_3, "Third run should NOT be cached (Schema changed)")
        
        # Check state updated
        new_state = engine.get_resource_state(resource_id)
        self.assertNotEqual(state["fingerprint"], new_state["fingerprint"], "Fingerprint should update")

if __name__ == "__main__":
    unittest.main()
