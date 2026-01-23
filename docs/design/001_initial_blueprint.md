# Project Prospector: Blueprint & Design Document

## 1. Executive Summary
**Project Prospector** is an autonomous, agentic AI system designed to mine enterprise data in **various formats** (Logs, CSVs, PDFs, SQL) to extract critical information and build a persistent **Knowledge Base**.

Unlike simple ETL tools, Prospector acts as an intelligent "Gold Miner." It doesn't just move data; it equips dynamic "Skills" to:
1.  **Extract Patterns**: Turn millions of raw log lines into a clear "System Status" report.
2.  **Predict Trends**: Analyze historical data (e.g., investment stats) to forecast future performance.
3.  **Build Knowledge**: Consolidate findings into a queryable knowledge graph.

The project includes a **Marketing Platform** (Promotional Website) to showcase the tool's capabilities with a premium, narrative-driven aesthetic.

## 2. Core Philosophy: "Zero-Copy" Architecture
Prospector differentiates itself from traditional ETL/Data Warehouse solutions via a strict **"Compute-to-Data"** approach.

1.  **Zero-Copy / Read-Only**: We do **not** replicate the enterprise data lake. Prospector views the data in-place, extracting only insights.
2.  **The Lens (PII Masking)**: All raw data is viewed through a deterministic "Security Lens" that hashes sensitive entities (names, IPs) *before* they enter the agent's context.
3.  **Knowledge Layer**: We build a lightweight, high-value "Knowledge Graph" on top of the heavy, raw data.
    -   *Raw Data*: "10GB of logs" (We don't store this).
    -   *Knowledge*: "System latency spikes every Tuesday at 2 AM" (We store this).
4.  **Vector Strategy**: We build vector indices on *insights* and *summaries*, not raw rows. This allows semantic search ("Show me financial risks") to link back to precise SQL queries ("SELECT * FROM investments WHERE trend='down'").

### 2. Core Skill Implementations

#### A. Data Ingestion & Safety
*   **Safety First (PII Masking)**:
    *   **Architecture**: Decoupled Shared Submodule (`shared_skills/pii_masker`).
    *   **Logic**: "Zero-Copy" PII Masking using deterministic hash tokens (`[NAME_A1B2]`).
    *   **Capabilities**: Recursive masking of JSON/Structured data, handling business logic exceptions (e.g. `stock_name` is safe, `client_name` is masked).
*   **The Sifter (Hybrid Log Analysis)**:
    *   **Goal**: Cost-effective log mining.
    *   **Design**: "The Funnel".
        1.  **Tier 1 (Edge)**: Local LLMs (Ollama/Gemma 2) filter 90% of noise.
        2.  **Tier 2 (Speed)**: **Gemini 2.0 Flash** summarises chunks.
        3.  **Tier 3 (Brain)**: **Gemini 2.0 Pro** performs root cause analysis on high-signal data.

#### B. Knowledge Extraction
*   **The Lantern**:
    *   **Goal**: Metadata discovery and file system scanning.
*   **The Pickaxe (Precision Extraction)**:
    *   **Goal**: Safe SQL/LogQL execution.
    *   **Design**: **Explicit Schema Only**. Uses DDL/Foreign Keys to trace "Veins" (related records). No guessing.
*   **The Cartographer (Relationship Discovery)**:
    *   **Goal**: Inferring hidden relationships in legacy/messy schemas.
    *   **Design**: **"Trust, But Verify"**.
        1.  **Scout (AI)**: Suggests candidates (e.g. `ShipVia` -> `ShipperID`) via semantic analysis.
        2.  **Guardrail (Python)**: Verifies using **Data Inclusion Ratio** (>95% overlap).

#### C. The Pan (Bulk Processing)
*   **Goal**: Map/Reduce operations on large datasets.

## 3. Core Architecture: The "Skills Box" Engine
The system follows a **Dynamic Agentic Architecture**, decoupling the core reasoning engine from specific capabilities.

### 2.1 The Miner (Core Agent)
- **Role**: Orchestrator and Decision Maker.
- **Responsibility**: Assessing the environment, selecting the right skill from the "Box," and planning the exploration path.
- **Tech**: Python based Agent loop (using LangGraph or a custom state machine).
- **LLM Strategy**: Hybrid. High-intelligence model (e.g., Gemini 1.5 Pro) for planning/reasoning, and lower-cost/faster models (e.g., Gemini 1.5 Flash) for bulk processing (The "Pan").

61: ### 2.2 The Skills Box (Capability Registry)
62: A modular system where skills are defined as **Antigravity Skills** (directories with `SKILL.md` + Scripts).
63: - **Dynamic Runtime Loading**: Skills are resolved and loaded **at runtime** (when the agent needs them).
    -   **Resolution Strategy**:
        1.  **Local**: `prospector/skills/` (Custom logic).
        2.  **Global**: `~/.gemini/antigravity/skills/` (Standard capabilities).
64: - **Skill Interface**: Standardization of Input (Context, Goal) and Output (Artifacts, structured data).

### 2.3 The Mine (Data Layer)
- **Connectors**: Read-only adapters for:
    -   **Unstructured**: System Logs (Splunk, ELK), Raw Text Files.
    -   **Structured**: SQL Databases, Investment CSVs/Excel.
-   **Knowledge Base**: A persistent local store (`knowledge.db` + ChromaDB) for **Metadata & Insights Only**.
    -   *Stored*: Relationship graphs, Log Regex patterns, Forecast models.
    -   *Not Stored*: Raw log lines, Customer PII, Transaction rows.

## 3. Enhanced Skills Catalog
Building on the initial concept, we define the following formal Skills to address specific user needs:

### 🔦 Skill 1: The Lantern (Cartography & Metadata)
*Focus: situational Awareness*
- **Capabilities**: Schema inference, PII detection, Data Lineage mapping.
- **Innovation**: Uses "Shadow Mapping"—crawling metadata tables to build a graph of data relationships without querying the heavy data itself.

### ⛏️ Skill 2: The Pickaxe (Precision Extraction)
*Focus: Targeted Retrieval*
- **Capabilities**: Text-to-SQL (Dialect aware), LogQL generation, API Graph traversal.
- **Enhancement**: **"Vein Tracing"**—if a query returns interesting data (e.g., a specific error ID), the Pickaxe automatically generates follow-up queries to trace that ID across other tables.

### 🥘 Skill 3: The Pan (Pattern Recognition & Sifting)
*Focus: Log Analysis & Noise Reduction*
- **Use Case**: **Massive System Logs**.
- **Capabilities**:
    -   **Log Clustering**: Groups 100,000 log lines into 5 distinct "Patterns" (e.g., "Connection Timeout Pattern").
    -   **Anomaly Detection**: Identifies deviations from normal baselines.
-   **Outcome**: Generates a "System Status" report from raw text trails.

### ⚖️ Skill 4: The Assayer (Forecasting & Value Assessment)
*Focus: Analytics & Prediction*
- **Use Case**: **Investment History & Financials**.
- **Capabilities**:
    -   **Trend Prediction**: Uses time-series analysis (ARIMA or LLM-based reasoning) to project future states based on monthly history.
    -   **Summarization**: Condenses complex data tables into executive summaries.

## 4. Technical Stack

| Component | Technology | Rationale |
| :--- | :--- | :--- |
| **Language** | Python 3.10+ | Dominant in Data/AI ecosystem. |
| **Orchestration** | LangGraph / LangChain | robust state management for multi-step agents. |
| **Data Engine** | DuckDB | Embeddable OLAP DB for local analysis ("The Pan" sifting). |
| **Interface** | FastAPI + React | Type-safe backend + Rich frontend. |
| **Documentation** | MkDocs Material | Technical documentation. |
| **Frontend Site** | Next.js + Tailwind + Framer Motion | Performance and animations for the promo site. |

## 5. Frontend Design: The Promotional Site
*Objective: To sell the vision of "Turning Data into Gold."*

### Aesthetics
- **Theme**: **"Digital Alchemy"**. Dark, charcoal backgrounds with accents of **Luminous Gold** (#FFD700) and **Electric Blue** (data streams).
- **Style**: Glassmorphism (frosted panels), large typography, subtle noise textures (rock/ore feel).

### Key Sections
1.  **Hero Section**:
    -   *Visual*: A 3D or Parallax 2D animation of a robotic prospector standing at the edge of a digital canyon.
    -   *Headline**: "Stop Digging. Start Mining."
    -   *Subtext*: "The Autonomous AI Agent that turns raw enterprise data into actionable gold."
    -   *CTA*: "Enter the Mine" (Demo Request).

2.  **The "Skills Box" Interactive Demo**:
    -   A scroll-triggered animation where the user scrolls down, and the robot physically swaps tools (Lantern -> Pickaxe) to demonstrate the flow.
    -   *Micro-interaction*: Hovering over "The Pan" causes it to shake and glow (sifting gold).

3.  **Use Case Carousel (The Gold Nuggets)**:
    -   Cards styled like precious metal ingots.
    -   "Found: $50k Cloud Waste", "Found: Critical Security Leak", "Found: Legacy Code Bottleneck".

4.  **Security Trust Badge**:
    -   "Read-Only Architecture" and "On-Premise Capable" highlighted prominently.

## 6. Security & Governance (Enterprise Ready)
-   **The Canary Protocol**: Before running a heavy query ("Swinging the Pickaxe"), the agent runs a `LIMIT 1` or `EXPLAIN` query to estimate load.
-   **Audit Trails**: Every action (query generated, row read) is logged to an immutable ledger.
-   **Human-in-the-Loop**: "The Assayer" cannot publish a report without human review if the confidence score is below a threshold.

## 7. Implementation Roadmap
1.  **Phase 1: Foundation**: Set up Python project, `Agent` class, and "Lantern" skill (Metadata read).
2.  **Phase 2: The Core Loop**: Implement the "Equip" logic to swap skills. Build "Pickaxe" for Postgres.
3.  **Phase 3: The Promotional/Demo Site**: Build the Next.js landing page.
4.  **Phase 4: Advanced Skills**: Add "The Pan" with anomaly detection algorithms.
