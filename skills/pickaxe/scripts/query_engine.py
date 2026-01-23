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
# --- MOCK DATABASE & SCHEMA (The Mine) ---
MOCK_DB = {
    "users": [
        {"id": 101, "name": "Bruce Wayne", "email": "bruce@wayne.com", "role": "admin"},
        {"id": 102, "name": "Clark Kent", "email": "clark@dailyplanet.com", "role": "editor"},
    ],
    "orders": [
        # Explicitly uses 'buyer_id' instead of 'user_id' to prove we aren't name-guessing
        {"id": 5001, "buyer_id": 101, "amount": 999.99, "status": "shipped"},
        {"id": 5002, "buyer_id": 102, "amount": 10.50, "status": "pending"},
    ],
    "logs": [
        {"timestamp": "2024-01-01", "u_id": 101, "event": "Login success"},
    ]
}

# Explicit DDL / Constraints Definition
# In a real scenario, this would be fetched via "information_schema" or parsing DDL.
MOCK_SCHEMA = {
    "users": {
        "primary_key": "id",
        "foreign_keys": []
    },
    "orders": {
        "primary_key": "id",
        "foreign_keys": [
            # Defines: orders.buyer_id -> users.id
            {"column": "buyer_id", "references_table": "users", "references_column": "id"}
        ]
    },
    "logs": {
        "primary_key": None,
        "foreign_keys": [
             # Defines: logs.u_id -> users.id
            {"column": "u_id", "references_table": "users", "references_column": "id"}
        ]
    }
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
    "Explicit Vein Tracing": Finds records related to this ID using EXPLICIT SCHEMA definitions.
    Does NOT guess column names.
    """
    vein_report = []
    
    # Check if we know the schema for the starting table
    if original_table not in MOCK_SCHEMA:
        return f"No schema definition found for {original_table}. Cannot trace veins."

    source_pk = MOCK_SCHEMA[original_table].get("primary_key")
    
    if not source_pk:
        return f"Table {original_table} has no primary key defined. Cannot trace."

    vein_report.append(f"--- Tracing Vein for {original_table}.{source_pk} = {target_id} ---")
    
    # Strategy: Find all tables that Reference US (Reverse Lookup)
    # Because we are starting with a PK (e.g. user_id=101), we want to find who points to us.
    
    for table_name, schema in MOCK_SCHEMA.items():
        if table_name == original_table: continue
        
        # Check this table's foreign keys
        for fk in schema.get("foreign_keys", []):
            if fk["references_table"] == original_table and fk["references_column"] == source_pk:
                # FOUND A LINK!
                # This table points to us.
                # e.g. orders.buyer_id -> users.id
                local_col = fk["column"]
                
                rows = MOCK_DB.get(table_name, [])
                matches = [row for row in rows if row.get(local_col) == target_id]
                
                if matches:
                    count = len(matches)
                    sample = matches[:1]
                    masked_sample_obj = masker.mask_document_data(sample)
                    masked_sample = json.dumps(masked_sample_obj)
                    vein_report.append(f"Linked via FK ({table_name}.{local_col} -> {original_table}.{source_pk}): Found {count} records: {masked_sample}")

    if len(vein_report) == 1:
        return "No explicitly linked records found."
        
    return "\n".join(vein_report)
