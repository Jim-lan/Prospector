import sys
import os
import json
import unittest

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from skills.cartographer.scripts.explorer import propose_implicit_relationships

class TestCartographerNorthwind(unittest.TestCase):
    
    def test_trust_but_verify_northwind(self):
        """
        Runs the 'Trust But Verify' pipeline on the real Northwind DB.
        Expects:
        1. 'ShipVia' -> 'ShipperID' (Legacy Naming) Confirmed
        2. 'Order Details' (Space in name) handled correctly
        3. 'Freight' -> 'UnitsInStock' (Hallucination) Rejected
        """
        db_path = os.path.abspath("tests/data/northwind.db")
        if not os.path.exists(db_path):
            self.skipTest("Northwind DB not found. Download it first.")
            
        print(f"\n--- Running Discovery on {db_path} ---")
        
        results = propose_implicit_relationships(db_path)
        print(json.dumps(results, indent=2))
        
        # 1. Verify ShipVia -> ShipperID (The Legacy Case)
        ship_link = next((r for r in results if r["candidate"]["child_col"] == "ShipVia"), None)
        self.assertIsNotNone(ship_link, "Scout failed to find ShipVia candidate")
        self.assertEqual(ship_link["status"], "PROPOSAL_READY")
        self.assertEqual(ship_link["verification"]["type"], "Strong Relationship (Confirmed)")
        self.assertGreater(ship_link["verification"]["score"], 0.95)
        
        # 2. Verify Order Details handling (Spaces in names)
        # Order Details.ProductID -> Products.ProductID
        prod_link = next((r for r in results if r["candidate"]["child_table"] == "Order Details"), None)
        self.assertIsNotNone(prod_link, "Scout failed to find Order Details candidate")
        self.assertEqual(prod_link["status"], "PROPOSAL_READY")
        
        # 3. Verify Hallucination Rejection
        # Freight -> UnitsInStock
        bad_link = next((r for r in results if r["candidate"]["child_col"] == "Freight"), None)
        self.assertIsNotNone(bad_link, "Scout failed to simulate hallucination")
        self.assertEqual(bad_link["status"], "REJECTED_BY_GUARDRAIL")
        self.assertLess(bad_link["verification"]["score"], 0.1) # Should be near zero overlap

if __name__ == "__main__":
    unittest.main()
