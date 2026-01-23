# 3. Hybrid Storage Strategy (DuckDB + Vector)

Date: 2025-11-20

## Status
Accepted

## Context
We needed to store massive log volumes for analytics *and* support semantic search, but a single database type wasn't efficient for both.

## Decision
Implement a **Dual-Write Ingestion Pipeline**:
1.  **DuckDB**: Stores structured logs for fast SQL aggregation and time-window retrieval.
2.  **ChromaDB**: Stores vector embeddings of log summaries for semantic retrieval.

## Consequences
*   **Pros**: Best of both worlds (Fast Analytics + Semantic Search).
*   **Cons**: Complexity in ingestion (keeping two stores in sync) handled by "The Assayer".
