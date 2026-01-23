# 5. Hybrid LLM Pipeline (Gemini 2.0)

Date: 2026-01-22

## Status
Accepted

## Context
"The Sifter" needs to process massive log volumes. Sending everything to an "Intelligence" model is too slow/expensive.

## Decision
Implement a strictly tiered **"Intelligence Funnel"**:
1.  **Tier 1 (The Edge)**: **Local LLM (Gemma 2 / Llama 3)**. Runs on-device. Filters noise (90% reduction).
2.  **Tier 2 (The Speed)**: **Gemini 2.0 Flash**. High-throughput summarization of filtered chunks.
3.  **Tier 3 (The Brain)**: **Gemini 2.0 Pro**. Complex Root Cause Analysis (RCA) on the finalized summary.

## Consequences
*   **Pros**: 100x cost reduction for log analysis. "The Sifter" skill was created to enforce this.
*   **Cons**: Multi-model orchestration complexity.
