import sqlite3
import os
import sys
import json
from typing import Dict, List, Any

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))
from skills.pii_masker.scripts.masker import PIIMasker

def discover_sqlite_schema(db_path: str) -> Dict[str, Any]:
    """
    Connects to a SQLite database and extracts table schemas.
    
    Args:
        db_path (str): Path to the sqlite database file.
    
    Returns:
        Dict: A dictionary containing table names and their column definitions.
    """
    if not os.path.exists(db_path):
        return {"error": f"Database not found at {db_path}"}

    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # Get list of tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
        tables = [row[0] for row in cursor.fetchall()]
        
        schema = {}
        for table in tables:
            cursor.execute(f"PRAGMA table_info({table});")
            columns = cursor.fetchall()
            # Format: (cid, name, type, notnull, dflt_value, pk)
            schema[table] = [
                {"name": col[1], "type": col[2], "primary_key": bool(col[5])}
                for col in columns
            ]
            
        conn.close()
        
        # SECURITY: Mask the schema output
        masker = PIIMasker()
        # Serialize, Mask, Deserialize to ensure deep cleaning of all keys/values
        schema_str = json.dumps({"tables": schema})
        secure_schema_str = masker.mask_text_only(schema_str)
        return json.loads(secure_schema_str)
    except Exception as e:
        return {"error": str(e)}

def mock_scan_network(target: str) -> str:
    """Simulates a network scan for data sources."""
    return f"Scanning {target}... Found potentially 3 hidden data lakes."
