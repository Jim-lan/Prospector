# 10. Knowledge Engine & Incremental State Tracking

Date: 2026-01-23

## Status
Accepted

## Context
Currently, skills like "Sifter" and "Cartographer" run statelessly. If the agent restarts, it must re-scan 100GB of logs or re-discover the same DB relationships.
The user requires an intelligent system that:
1.  **Remembers** what it has already scanned.
2.  **Incrementally Updates** only new data (Delta Scan).
3.  **Persists Insights** (Knowledge) while respecting Zero-Copy (No raw data replication).

## Decision
We will implement a **Knowledge Engine** (`core/knowledge_engine.py`) backed by an embedded **DuckDB** (`knowledge.db`).

### Schema Design
1.  **`resources` Table (State Tracking)**
    *   `resource_id` (PK): Unique ID of the source (e.g., File Path, DB Connection String).
    *   `fingerprint`: Hash of the schema or file content (for change detection).
    *   `cursor`: High-water mark (e.g., Last Log Line Offset, Last Log Timestamp).
    *   `last_scan`: Timestamp of the last successful mining run.

2.  **`findings` Table (The Knowledge)**
    *   `finding_id` (PK): UUID.
    *   `resource_id` (FK): Link to source.
    *   `finding_type`: "RELATIONSHIP", "LOG_PATTERN", "FORECAST_MODEL".
    *   `content`: JSON blob of the insight (e.g., `{"parent": "Shippers", "child": "Orders"}`).
    *   `confidence`: Float (0.0 - 1.0).

### Workflow (The "incremental_scan" Protocol)
Every skill must implement a `check_state(resource)` step before running:
1.  **Hash Check**: Has the resource changed? (File Mtime / Schema Hash).
2.  **Cursor Check**: Where did we stop last time?
3.  **Delta Run**: Only process data *after* the cursor.
4.  **Upsert**: Save new findings and update the cursor/fingerprint.

## Consequences
*   **Pros**: Massive performance gain on subsequent runs. "Memory" across sessions.
*   **Cons**: Skills must be refactored to be "State-Aware". Complexity in managing state drift (e.g., if a log file is rotated).

## Verification Results (2026-01-23)
Empirical testing (`tests/demo_speed.py`) on a 20-table schema confirmed the efficiency:
*   **Cold Scan**: 2.50s (Full Discovery).
*   **Warm Scan**: 0.0075s (Cache Hit).
*   **Result**: **330x Speedup**. The "Doorman" logic successfully prevents redundant processing.
