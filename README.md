# Project Prospector

**"Stop Digging. Start Mining."**

Project Prospector is an autonomous, agentic AI system designed to mine enterprise data for high-value insights. Instead of just moving dirt around (ETL), Prospector acts as an intelligent "Gold Miner," dynamically equipping specific capabilities ("Skills") to explore, extract, refine, and appraise data from diverse enterprise sources.

## Core Architecture

Prospector uses a **Dynamic Agentic Architecture** consisting of:

-   **The Miner**: The core autonomous agent that orchestrates the mining process.
-   **The Skills Box**: A modular system where capabilities (Lantern, Pickaxe, Pan, Assayer) are loaded on demand.
-   **The Mine**: Read-only connectors to enterprise data sources (SQL, Logs, Docs).

### System Diagram

```mermaid
graph LR
    %% ---------------------------------------------------------
    %% 1. THE CORPORATE DATA MINE (Source - Left)
    %% ---------------------------------------------------------
    subgraph Data_Mine ["THE CORPORATE DATA MINE"]
        direction TB
        
        %% Unstructured Data (Top Block)
        subgraph Unstructured ["Unstructured Knowledge"]
            direction TB
            
            subgraph Docs_Group ["Documents"]
                Design[Design Docs]
                Maint[Maintenance Manuals]
                Biz[Business Requirements]
                PDFs[Contracts & PDFs]
            end
            
            subgraph Tech_Group ["Technical Assets"]
                SysLogs[System Logs / Splunk]
                Trace[App Traces / Datadog]
                Code[Source Code / Git]
                Config[YAML / Terraform]
            end
        end

        %% Structured Data (Bottom Block)
        subgraph Structured ["Structured Systems of Record"]
            direction TB
            
            subgraph LOB_Retail ["LOB: Retail Banking"]
                Domain_Acc["Domain: Accounts"]
                System_Core[("Core Banking DB")]
                System_Ledger[("General Ledger")]
                
                Domain_Acc --> System_Core
                Domain_Acc --> System_Ledger
            end
            
            subgraph LOB_Invest ["LOB: Investment"]
                Domain_Trade["Domain: Trading"]
                System_Order[("Order Management DB")]
                
                Domain_Trade --> System_Order
            end
        end
    end

    %% ---------------------------------------------------------
    %% 2. THE CONNECTION LAYER (Bridge - Middle)
    %% ---------------------------------------------------------
    subgraph Connectors ["Ingestion Layer"]
        direction TB
        Doc_Conn[Document Parsers]
        Log_Conn[Log Streamers]
        Code_Conn[Code Analyzers]
        SQL_Conn[SQL Connectors]
    end

    %% ---------------------------------------------------------
    %% 3. PROSPECTOR (Destination - Right)
    %% ---------------------------------------------------------
    subgraph Prospector_Layer ["PROSPECTOR: SENTIENT LAYER"]
        direction TB
        Agent[Autonomous Agent]
        Graph[Knowledge Graph]
        Memory[Vector Memory]
        Search[Semantic Search]
        Alerts[Governance Alerts]
        
        Agent <--> Graph
        Agent <--> Memory
        Graph <--> Search
        Agent --> Alerts
    end

    %% ---------------------------------------------------------
    %% CONNECTIONS (Flow Left -> Right)
    %% ---------------------------------------------------------
    
    %% Unstructured Flows
    Design & Maint & Biz & PDFs -.-> Doc_Conn
    SysLogs & Trace -.-> Log_Conn
    Code & Config -.-> Code_Conn
    
    %% Structured Flows
    System_Core & System_Ledger & System_Order ==> SQL_Conn

    %% Bridge to Prospector
    Doc_Conn & Log_Conn & Code_Conn & SQL_Conn ==> Prospector_Layer

    %% ---------------------------------------------------------
    %% STYLING
    %% ---------------------------------------------------------
    classDef default fill:#F8FAFC,stroke:#64748B,stroke-width:1px,color:#0F172A;
    classDef layer fill:#EFF6FF,stroke:#1E40AF,stroke-width:2px,color:#1E3A8A;
    classDef miner fill:#F1F5F9,stroke:#475569,stroke-width:2px,color:#0F172A;
    classDef resource fill:#FFFFFF,stroke:#94A3B8,stroke-width:1px,color:#0F172A;
    classDef db fill:#E2E8F0,stroke:#334155,stroke-width:2px,color:#0F172A,shape:cylinder;
    
    class Prospector_Layer,Data_Mine,Connectors layer;
    class Structured,Unstructured,LOB_Retail,LOB_Invest,Docs_Group,Tech_Group miner;
    class Design,Maint,Biz,PDFs,SysLogs,Trace,Code,Config,Agent,Graph,Memory,Search,Alerts,Domain_Acc,Domain_Trade,Doc_Conn,Log_Conn,Code_Conn,SQL_Conn resource;
    class System_Core,System_Ledger,System_Order db;
    
    style Prospector_Layer fill:#FFFBEB,stroke:#B45309,stroke-width:4px,color:#78350F
```

## What this demonstrates to employers

1.  **Autonomous Agent Orchestration**: Designing stateful agents that decompose complex ambiguity into execution plans (The "Miner"), managing context and error recovery.
2.  **Enterprise Data Integration**: Architecting scalable patterns for ingesting and linking disparate data sources—unstructured (PDFs, Docs), structured (SQL, ERPs), and semi-structured (Logs).
3.  **Production-Grade Agentic RAG**: Going beyond simple vector lookups/RAG to implement intent detection, self-correction, and multi-step reasoning capabilities.
4.  **Full-Stack Product Engineering**: Integrating a modern, high-performance Next.js frontend with robust Python AI microservices, prioritizing UX and responsiveness.
5.  **Robust Systems Thinking**: Prioritizing a "Design-First" approach (ADRs, blueprints), PII governance, and deterministic evaluation in non-deterministic AI systems.

> **Project Goal**: Reduce the time-to-insight for legacy data analysis by **50%** compared to manual SQL/Excel workflows.

## Roadmap / Next

-   **Phase 1: Core Loop (Foundation)**: "Miner" agent with basic skill switching and static decision tree.
-   **Phase 2: The Lantern**: Metadata crawling and basic schema discovery (ignoring full lineage for now).
-   **Phase 3: The Pickaxe**: READ-ONLY SQL integration (Text-to-SQL) and document parsing.
-   **Phase 4: The Pan & Polish**: Anomaly detection heuristics, promotional website, and simple anomaly viz.
-   **Phase 5: The Diviner (Scale)**:
    -   **Predictive Analytics**: "Diviner" skill for time-series forecasting.
    -   **Vector Memory**: Integrating chroma/duckdb for long-term recall.
    -   **Beta Testing**: End-to-end simulations on synthetic enterprise datasets.

## Evaluation Approach

Our evaluation strategy prioritizes **reliability over creativity**:

-   **Unit Tests**: Standard `pytest` suite for deterministic utility functions and API endpoints.
-   **Agent Evals (LLM-as-a-Judge)**: A dedicated "Eval Agent" grades the Miner's plans against a "Golden Set" of known user intents and expected outcomes.
-   **Human-in-the-Loop**: An interface for operators to review and correct agent actions, feeding back into the eval dataset.

## Getting Started

### Prerequisites

-   Python 3.10+
-   Node.js 18+ (for the frontend)

### Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/your-org/prospector.git
    cd prospector
    ```

2.  (Coming Soon) Install Python dependencies:
    ```bash
    pip install -r requirements.txt
    ```

3.  (Coming Soon) Run the Promotional Site:
    ```bash
    cd web
    npm install
    npm run dev
    ```

## Documentation
-   [Design Blueprint](docs/design/001_initial_blueprint.md)
-   [Architecture Decisions (ADR Link)](docs/architecture_decisions/)

## Governance & Contributing
> **CRITICAL**: Before writing any code, you MUST read the [Development Manifesto & SOP](docs/CONTRIBUTING.md).

Prospector follows a strict "Design-First, Trust-But-Verify" development lifecycle. All changes must include:
1.  Updated ADR/Design Docs.
2.  Verified Unit & Feature Tests.
3.  Design Alignment Check.
