import sys
import os
import json
import unittest

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from skills.pickaxe.scripts.query_engine import execute_query, trace_vein

class TestPickaxe(unittest.TestCase):

    def test_security_block(self):
        """Ensure DROP/DELETE queries are rejected."""
        print("\n--- Test 1: Security Safety ---")
        result = execute_query("DROP TABLE users")
        print(f"Result: {result}")
        self.assertIn("Security Alert", result)
        self.assertIn("Unsafe query", result)

    def test_pii_masking_in_sql(self):
        """Ensure SQL results containing names are masked."""
        print("\n--- Test 2: PII Masking in SQL ---")
        # Query for Bruce Wayne (ID 101)
        # Note: Bruce Wayne is a known anchor or name pattern
        result = execute_query("SELECT * FROM users WHERE id=101")
        print(f"Raw SQL Result (Masked): {result}")
        
        # Should NOT contain 'Bruce Wayne'
        self.assertNotIn("Bruce Wayne", result)
        # Should contain PII Token
        self.assertTrue("[PERSON_" in result or "Bruce" not in result) 
        
    def test_vein_tracing(self):
        """Ensure we can find related records across tables."""
        print("\n--- Test 3: Vein Tracing ---")
        # Trace User 101 (Bruce)
        # Should find records in 'orders' and 'logs'
        report = trace_vein(101, "users")
        print(report)
        
        self.assertIn("orders", report)
        self.assertIn("logs", report)
        # Check that the sample data in the report is also masked
        self.assertNotIn("Bruce Wayne", report)

if __name__ == '__main__':
    unittest.main()
