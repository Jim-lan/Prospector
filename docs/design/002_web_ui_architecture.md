# 002. Web UI Architecture: The Command Center

**Date**: 2026-01-23
**Status**: DRAFT

## 1. Vision: Scalable Knowledge Building
Phase 1 built the "Engine". Phase 2 builds the **"Experience"**.
**Philosophy**: "Start Small, Grow Infinite."
*   **The Fractal Approach**: We do not boil the ocean. The tool starts by mapping **one system** (e.g., a single Log File or DB).
*   **Expansion**: It then expands to the Department -> Domain -> Cross-Corp level.
*   **Outcome**: As it scales, it automatically generates **Data Lineage**, **Audit Trails**, and **Governance Status** reports.

## 2. Core Experience ("Gemlan Tech")
*   **Brand**: **GEMLAN TECH**.
*   **Visual Identity**: High-Tech Commercial Hub at Sunrise.
    *   *Metaphor*: The "Sunrise" represents the illumination of dark data.
    *   *Palette*: Golden Sunrise (#FFD700), Corporate Steel (#64748B), Deep Ocean Blue (#0F172A).

## 3. Component Architecture (Next.js)

### A. The Landing Page (`/`)
*   **Hero**: A cinematic view of the **Gemlan Tech HQ** at sunrise.
    *   *Headline*: "Illuminating Your Enterprise Intelligence."
    *   *Subtext*: "From a single log file to cross-corporate governance. Build your knowledge graph, one brick at a time."
    *   *CTA*: "Start Exploration".
*   **Features Section**:
    *   **Universal Connectors**: Docs, Databases, Logs, Contracts.
    *   **Governance & Audit**: "The Lantern" skill automatically flags PII and schema drift.
    *   **Data Lineage**: "The Cartographer" traces data provenance across domains.

### B. The Dashboard (`/dashboard`)
The Command Center for incremental growth.
1.  **The Map (Center Stage)**:
    *   **Tech**: `React Flow`.
    *   **Function**: Visualizes the *current* scale of knowledge. Starts with one node, grows as you connect more data sources.

## 4. Technical Stack
*   **Framework**: Next.js 14+ (App Router).
*   **Styling**: Tailwind CSS + `framer-motion` (for "Magical" UI effects).
*   **State**: `zustand` (Frontend state) + `SWR` (Data fetching).
*   **Backend Integration**:
    *   **API Routes**: `/api/agent/scan`, `/api/knowledge/graph`.
    *   **Python Bridge**: Next.js executes Python scripts via `subprocess` (for MVP) or a dedicated FastAPI server (Scale).
    *   *Decision*: For simplicity in Phase 2, we will use **FastAPI** as a lightweight bridge between Next.js and the `core/`.

## 5. Implementation Stages
1.  **Skeleton**: Next.js Setup + FastAPI Bridge.
2.  **The Map**: Reading `knowledge.db` and rendering the Graph.
3.  **The Agent**: Wiring the "Run Skill" button to the Python Core.
