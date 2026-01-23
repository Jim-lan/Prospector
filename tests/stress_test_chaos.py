import sys
import os
import json
import shutil
import sqlite3
import unittest

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from skills.cartographer.scripts.explorer import propose_implicit_relationships

class TestCartographerChaos(unittest.TestCase):
    
    def setUp(self):
        source_db = os.path.abspath("tests/data/northwind.db")
        self.test_db = os.path.abspath("tests/data/chaos.db")
        
        if not os.path.exists(source_db):
            self.skipTest("Northwind DB not found. Download it first.")
            
        # Create fresh copy
        shutil.copyfile(source_db, self.test_db)
        self.conn = sqlite3.connect(self.test_db)
        
    def tearDown(self):
        self.conn.close()
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def test_three_levels_of_chaos(self):
        print("\n--- INITIATING CHAOS PROTOCOLS ---")
        cursor = self.conn.cursor()
        
        # --- LEVEL A: BLINDFOLD (Drop FKs) ---
        # Note: SQLite Foreign Keys are usually just metadata unless enforced. 
        # We simulate "Undiscovered" by simply not running the 'mapper' (Explicit) tool.
        # This test ONLY runs the 'explorer' (Implicit) tool.
        
        # --- LEVEL B: NAMING CHAOS (Simulate Legacy Migration) ---
        print("Executing Level B: Renaming Columns...")
        # 1. Orders.EmployeeID -> sales_rep_code
        cursor.execute("ALTER TABLE Orders RENAME COLUMN EmployeeID TO sales_rep_code")
        
        # 2. Products.SupplierID -> vendor_ref
        cursor.execute("ALTER TABLE Products RENAME COLUMN SupplierID TO vendor_ref")
        
        # --- LEVEL C: DATA SABOTAGE (Simulate Data Rot) ---
        print("Executing Level C: Deleting 20% of Parent Records...")
        # Delete Employees 8 and 9 (2 out of 9 = ~22%)
        # This keeps overlap score valid (> 50%) but imperfect (< 95%)
        cursor.execute("DELETE FROM Employees WHERE EmployeeID > 7")
        
        self.conn.commit()
        
        # --- EXECUTE PROSPECTOR ---
        print("Running Prospector Cartographer (Implicit Discovery)...")
        results = propose_implicit_relationships(self.test_db)
        print(json.dumps(results, indent=2))
        
        # --- VERDICT ---
        
        # 1. Check Level B (Semantic Discovery)
        # Did we find 'vendor_ref' -> 'SupplierID'? (Data was clean, Names were bad)
        vendor_link = next((r for r in results if r["candidate"]["child_col"] == "vendor_ref"), None)
        self.assertIsNotNone(vendor_link, "[FAIL] Failed to discover 'vendor_ref' semantic match.")
        self.assertEqual(vendor_link["verification"]["type"], "Strong Relationship (Confirmed)", 
                         "[FAIL] Vendor Ref should have 100% overlap (Strong).")
        
        # 2. Check Level C (Data Rot Resilience)
        # Did we find 'sales_rep_code' -> 'EmployeeID'? (Data was rot, Names were bad)
        sales_link = next((r for r in results if r["candidate"]["child_col"] == "sales_rep_code"), None)
        self.assertIsNotNone(sales_link, "[FAIL] Failed to discover 'sales_rep_code' semantic match.")
        
        # EXPECTATION: Score should be > 50% but < 95% due to sabotage
        score = sales_link["verification"]["score"]
        status = sales_link["verification"]["type"]
        
        print(f"Sales Rep Code Overlap Score: {score:.2%}")
        
        self.assertLess(score, 0.95, "Score should reflect the sabotage (missing parents).")
        self.assertGreater(score, 0.40, "Score should still be significant enough to detect.")
        self.assertEqual(status, "Potential/Weak Relationship", 
                         "Status should be downgraded to 'Potential' due to orphan records.")
        
        print("\n--- CHAOS TEST PASSED: System proved resilient. ---")

if __name__ == "__main__":
    unittest.main()
