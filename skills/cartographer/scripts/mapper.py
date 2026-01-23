import sqlite3
import json
import logging
from typing import List, Dict, Any

logger = logging.getLogger("Cartographer.Mapper")

def get_hard_defined_relationships(db_path: str) -> List[Dict[str, Any]]:
    """
    Phase 1: The "Ground Truth"
    Extracts explicit Foregin Keys defined in the DDL.
    Reliability: 100%
    """
    relationships = []
    
    try:
        conn = sqlite3.connect(db_path)
        cursor = conn.cursor()
        
        # 1. List all tables
        cursor.execute("SELECT name FROM sqlite_master WHERE type='table'")
        tables = [row[0] for row in cursor.fetchall()]
        
        for table in tables:
            # 2. Get Explicit FKs
            # PRAGMA foreign_key_list returns: (id, seq, table, from, to, on_update, on_delete, match)
            fks = cursor.execute(f"PRAGMA foreign_key_list('{table}')").fetchall()
            
            for fk in fks:
                relationships.append({
                    "type": "EXPLICIT_FK",
                    "child_table": table,
                    "child_col": fk[3],   # 'from'
                    "parent_table": fk[2], # 'to'
                    "parent_col": fk[4],   # 'to' column
                    "confidence": 1.0,
                    "status": "CONFIRMED"
                })
                
        conn.close()
        return relationships
        
    except Exception as e:
        logger.error(f"Failed to map explicit relationships: {e}")
        return [{"error": str(e)}]

if __name__ == "__main__":
    # Simple CLI for testing
    import sys
    if len(sys.argv) > 1:
        print(json.dumps(get_hard_defined_relationships(sys.argv[1]), indent=2))
