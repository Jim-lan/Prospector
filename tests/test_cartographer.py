import sys
import os
import json
import sqlite3
import unittest
import tempfile

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from skills.cartographer.scripts.mapper import get_hard_defined_relationships
from skills.cartographer.scripts.explorer import propose_implicit_relationships

class TestCartographer(unittest.TestCase):
    
    def setUp(self):
        # Create a temp DB
        self.db_fd, self.db_path = tempfile.mkstemp(suffix=".db")
        self.conn = sqlite3.connect(self.db_path)
        
    def tearDown(self):
        self.conn.close()
        os.close(self.db_fd)
        os.remove(self.db_path)

    def test_broken_northwind_scenario(self):
        """
        Simulates the User's Challenge:
        1. "Break" the schema (No FKs, renamed columns).
        2. Phase 1 (Mapper) should return NOTHING.
        3. Phase 2 (Explorer) should DISCOVER the relationship via Gates.
        """
        print("\n--- Setup: Creating 'Broken' Northwind Schema ---")
        
        # 1. Create Tables WITHOUT Explicit FKs
        # Parent Table
        self.conn.execute("""
            CREATE TABLE Employees (
                EmployeeID INTEGER PRIMARY KEY,
                FirstName TEXT,
                LastName TEXT
            )
        """)
        
        # Child Table with "Chaos" Naming (sales_rep_code instead of EmployeeID)
        self.conn.execute("""
            CREATE TABLE Orders (
                OrderID INTEGER PRIMARY KEY,
                OrderDate TEXT,
                sales_rep_code INTEGER  -- Ambiguous naming!
            )
        """)
        
        # 2. Add Data (To pass Cardinality Gate)
        # Employees (Unique IDs)
        self.conn.execute("INSERT INTO Employees VALUES (1, 'Nancy', 'Davolio')")
        self.conn.execute("INSERT INTO Employees VALUES (2, 'Andrew', 'Fuller')")
        
        # Orders (Many-to-One reference to 1 and 2)
        self.conn.execute("INSERT INTO Orders VALUES (101, '2024-01-01', 1)")
        self.conn.execute("INSERT INTO Orders VALUES (102, '2024-01-02', 2)")
        self.conn.execute("INSERT INTO Orders VALUES (103, '2024-01-03', 1)")
        self.conn.commit()
        
        # --- PHASE 1: GROUND TRUTH CHECK ---
        print("Running Phase 1 (Explicit Mapper)...")
        explicit = get_hard_defined_relationships(self.db_path)
        print(f"Explicit Results: {json.dumps(explicit, indent=2)}")
        
        # Should find NOTHING because we didn't define FKs
        self.assertEqual(len(explicit), 0, "Phase 1 should find 0 explicit FKs")
        
        # --- PHASE 2: DEEP THINK CHECK ---
        print("Running Phase 2 (Implicit Explorer)...")
        proposals = propose_implicit_relationships(self.db_path)
        print(f"Proposals: {json.dumps(proposals, indent=2)}")
        
        # We expect finding the relationship: Orders.sales_rep_code -> Employees.EmployeeID
        found = False
        for p in proposals:
            d = p['details']
            if d['child'] == "Orders.sales_rep_code" and d['parent'] == "Employees.EmployeeID":
                found = True
                # Validate Evidence
                self.assertGreater(p['evidence']['semantic_score'], 0.8, "Semantic score should be high")
                self.assertEqual(p['next_action'], "REQUIRES_HUMAN_CONFIRMATION")
                
        self.assertTrue(found, "Phase 2 FAILED to discover the hidden relationship!")

if __name__ == '__main__':
    unittest.main()
