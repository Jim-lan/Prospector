import sys
import os
import json
import logging
from typing import Dict, List, Any, Optional

# Setup Logging
logger = logging.getLogger("Pickaxe")

# Add project root path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

# Import PII Masker (Shared Submodule)
try:
    from skills.pii_masker.scripts.masker import PIIMasker
except ImportError:
    class PIIMasker:
        def mask_text_only(self, t): return t
    logger.warning("PIIMasker submodule not found. Using fallback.")

masker = PIIMasker()

# --- MOCK DATABASE (The Mine) ---
# Simulates a Real Enterprise DB
MOCK_DB = {
    "users": [
        {"id": 101, "name": "Bruce Wayne", "email": "bruce@wayne.com", "role": "admin"},
        {"id": 102, "name": "Clark Kent", "email": "clark@dailyplanet.com", "role": "editor"},
    ],
    "orders": [
        {"id": 5001, "user_id": 101, "amount": 999.99, "status": "shipped"},
        {"id": 5002, "user_id": 102, "amount": 10.50, "status": "pending"},
        {"id": 5003, "user_id": 101, "amount": 5000.00, "status": "processing"},
    ],
    "logs": [
        {"timestamp": "2024-01-01", "user_id": 101, "event": "Login success"},
        {"timestamp": "2024-01-02", "user_id": 101, "event": "Payment processing"},
        {"timestamp": "2024-01-02", "user_id": 102, "event": "Article published"},
    ]
}

def execute_query(query: str) -> str:
    """
    Executes a SAFE (Read-Only) SQL-like query on the Mock DB.
    Format: "SELECT * FROM <table> WHERE <col>=<val>"
    """
    # 1. SAFETY CHECK
    unsafe_keywords = ["DROP", "DELETE", "UPDATE", "INSERT", "ALTER", "TRUNCATE"]
    if any(k in query.upper() for k in unsafe_keywords):
        return json.dumps({"error": "Security Alert: Unsafe query rejected. Read-Only access allowed."})

    # 2. PARSE MOCK SQL (Simple Parser for Demo)
    # Supports: "SELECT * FROM users WHERE id=101"
    try:
        parts = query.split()
        if "FROM" not in parts[0:]: # Simple sanity check
             return json.dumps({"error": "Invalid SQL format. Use 'SELECT * FROM table'"})
             
        table_name = parts[3]
        
        # Filter logic
        results = []
        if table_name not in MOCK_DB:
             return json.dumps({"error": f"Table '{table_name}' not found."})
             
        raw_rows = MOCK_DB[table_name]
        
        # Check for WHERE clause
        if "WHERE" in query:
            where_idx = parts.index("WHERE")
            condition = "".join(parts[where_idx+1:]) # id=101
            key, val = condition.split("=")
            
            # Type casting for mock
            if val.isdigit(): val = int(val)
            
            results = [row for row in raw_rows if row.get(key) == val]
        else:
            results = raw_rows

        # 3. PII MASKING (Zero-Copy)
        # We mask the structured data before serialization
        safe_results = masker.mask_document_data(results)
        return json.dumps(safe_results, indent=2)

    except Exception as e:
        return json.dumps({"error": f"Query Execution Failed: {str(e)}"})


def trace_vein(target_id: int, original_table: str) -> str:
    """
    "Deep Mining": Finds all records across ALL tables related to this ID.
    Used when a query returns an interesting ID (e.g. user_id=101).
    """
    vein_report = []
    
    # Heuristic: Look for columns named '{original_table_singular}_id' or just 'user_id'
    # For this mock, we assume 'user_id' is the golden key.
    search_key = "user_id" 
    if original_table == "users":
        search_key = "user_id"
    else:
        # Generic fallback
        search_key = "id" 

    vein_report.append(f"--- Tracing Vein for {search_key}={target_id} ---")
    
    for table, rows in MOCK_DB.items():
        if table == original_table: continue # Skip self
        
        # Check if table has the key
        matches = [row for row in rows if row.get(search_key) == target_id]
        
        if matches:
            # Mask the findings
            count = len(matches)
            # We don't return full data to avoid context overflow, just a sample
            sample = matches[:1]
            masked_sample_obj = masker.mask_document_data(sample)
            masked_sample = json.dumps(masked_sample_obj)
            
            vein_report.append(f"Found {count} nuggets in '{table}': {masked_sample}")

    if len(vein_report) == 1:
        return "No further veins found."
        
    return "\n".join(vein_report)
