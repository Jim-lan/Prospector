# 7. "Trust, But Verify" Architecture for "The Cartographer"

Date: 2026-01-22

## Status
Accepted

## Context
Legacy databases often lack explicit Foreign Keys. We need discovery, but purely AI-based suggestions hallucinate relationships.

## Decision
Split the discovery process into two adversarial components:
1.  **The Scout (AI)**: "I think `ShipVia` means `Shipper`." (Semantic Intuition).
2.  **The Guardrail (Python)**: "I checked the data. 99% of `ShipVia` values exist in `Shippers`. Confirmed." (Mathematical Proof).

## Consequences
*   **Pros**: Handles legacy data and "Data Rot" (Partial overlaps) without hallucinating.
*   **Cons**: Requires executing `COUNT/SUM` queries on the data, which technically touches the data (though aggregates only).
