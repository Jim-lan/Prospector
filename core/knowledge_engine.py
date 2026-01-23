import duckdb
import os
import json
import logging
import uuid
from typing import Dict, Any, List, Optional
from datetime import datetime

logger = logging.getLogger("Prospector.KnowledgeEngine")

class KnowledgeEngine:
    def __init__(self, db_path: str = "knowledge.db"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        """Initializes the Knowledge Graph schema if not exists."""
        conn = duckdb.connect(self.db_path)
        try:
            # Table 1: Resources (State Tracking)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS resources (
                    resource_id TEXT PRIMARY KEY,
                    fingerprint TEXT,
                    cursor TEXT,
                    last_scan TIMESTAMP
                )
            """)
            
            # Table 2: Findings (The Insights)
            conn.execute("""
                CREATE TABLE IF NOT EXISTS findings (
                    finding_id TEXT PRIMARY KEY,
                    resource_id TEXT,
                    finding_type TEXT,
                    content JSON,
                    confidence FLOAT,
                    created_at TIMESTAMP,
                    FOREIGN KEY (resource_id) REFERENCES resources(resource_id)
                )
            """)
        finally:
            conn.close()

    def get_resource_state(self, resource_id: str) -> Optional[Dict[str, Any]]:
        """Returns the last known state (fingerprint/cursor) of a resource."""
        conn = duckdb.connect(self.db_path)
        try:
            result = conn.execute(
                "SELECT fingerprint, cursor, last_scan FROM resources WHERE resource_id = ?",
                [resource_id]
            ).fetchone()
            
            if result:
                return {
                    "fingerprint": result[0],
                    "cursor": result[1],
                    "last_scan": result[2]
                }
            return None
        finally:
            conn.close()

    def update_resource_state(self, resource_id: str, fingerprint: str, cursor: Optional[str] = None):
        """Updates the state of a resource after a successful scan."""
        conn = duckdb.connect(self.db_path)
        try:
             conn.execute("""
                INSERT INTO resources (resource_id, fingerprint, cursor, last_scan)
                VALUES (?, ?, ?, ?)
                ON CONFLICT (resource_id) DO UPDATE SET
                    fingerprint = excluded.fingerprint,
                    cursor = excluded.cursor,
                    last_scan = excluded.last_scan
            """, [resource_id, fingerprint, cursor, datetime.now()])
        finally:
            conn.close()

    def add_finding(self, resource_id: str, finding_type: str, content: Dict[str, Any], confidence: float):
        """Persists a new insight."""
        conn = duckdb.connect(self.db_path)
        try:
            finding_id = str(uuid.uuid4())
            conn.execute("""
                INSERT INTO findings (finding_id, resource_id, finding_type, content, confidence, created_at)
                VALUES (?, ?, ?, ?, ?, ?)
            """, [finding_id, resource_id, finding_type, json.dumps(content), confidence, datetime.now()])
        finally:
            conn.close()

    def get_findings(self, resource_id: str) -> List[Dict[str, Any]]:
        """Retrieves all findings for a specific resource."""
        conn = duckdb.connect(self.db_path)
        try:
            rows = conn.execute(
                "SELECT finding_type, content, confidence FROM findings WHERE resource_id = ?",
                [resource_id]
            ).fetchall()
            
            results = []
            for row in rows:
                results.append({
                    "type": row[0],
                    "content": json.loads(row[1]),
                    "confidence": row[2]
                })
            return results
        finally:
            conn.close()
