# 6. Explicit Schema Enforcement for "The Pickaxe"

Date: 2026-01-22

## Status
Accepted

## Context
Early attempts to find related records ("Vein Tracing") used heuristic name matching (`user_id` == `user_id`). This is unsafe for enterprise data with critical foreign keys.

## Decision
"The Pickaxe" is strictly forbidden from guessing. It must use **Explicit DDL / information_schema** to identify Foreign Keys.

## Consequences
*   **Pros**: 100% Deterministic Safety.
*   **Cons**: Requires Read-Only access to Schema Metadata. "Guessing" is forbidden in this tool, limiting it to well-structured DBs.
