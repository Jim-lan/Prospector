# 2. Zero-Copy "Compute-to-Data" Architecture

Date: 2026-01-20

## Status
Accepted

## Context
Enterprise users are wary of copying sensitive data into new "Black Box" AI databases. Compliance with PII regulations is difficult if data is replicated across multiple stores.

## Decision
Prospector will **not** replicate raw data. It will process data in-place and extract strictly the insights/metadata needed for the Knowledge Graph.
PII is masked *deterministically* before it ever leaves the client environment (even to the LLM).

## Consequences
*   **Pros**: High privacy compliance. Lower storage costs. No data consistency issues (Source of Truth remains the Source).
*   **Cons**: Higher latency for deep historical analysis as we must query the source on-the-fly via connectors ("The Pickaxe") rather than a local cache.
