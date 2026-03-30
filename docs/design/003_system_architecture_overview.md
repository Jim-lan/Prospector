# System Architecture: The Prospector & The Mine

This document visualizes the high-level relationship between **Prospector** (The Sentient Layer) and the **Corporate Data Mine** (The Raw Material).

## The Stratigraphy of Data

Prospector sits atop the existing corporate ecosystem, treating every artifact—whether a structured database row or a forgotten maintenance manual—as a mineable resource.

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

## Description of Layers

### 1. Prospector (Top Layer)
The unified interface that consumes the raw material. It doesn't replace the systems below; it maps them.
- **Inputs**: Normalized streams from the connectors.
- **Outputs**: Insights, Lineage, Search Results, Alerts.

### 2. The Data Mine (Bottom Layer)
The existing corporate reality.

#### Structured Data (The "Skeleton")
- **Lines of Business (LOB)**: The highest organizational unit (e.g., Retail, Investment).
- **Domains**: Functional groupings within an LOB (e.g., Accounts, Trading).
- **Systems/Databases**: The actual physical databases holding state (e.g., Oracle, Postgres).

#### Unstructured Data (The "Flesh")
- **Documents**: The "why" and "how" behind the data.
    - *Design Docs*: Explain why a table structure exists.
    - *Maintenance Docs*: Explain how to fix it when it breaks.
    - *Business Docs*: Explain the regulatory requirement behind a column.
- **Logs**: The heartbeat of the system (Access logs, Error logs).
- **Code**: The logic that manipulates the data (Repositories).
