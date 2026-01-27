# System Architecture: The Prospector & The Mine

This document visualizes the high-level relationship between **Prospector** (The Sentient Layer) and the **Corporate Data Mine** (The Raw Material).

## The Stratigraphy of Data

Prospector sits atop the existing corporate ecosystem, treating every artifact—whether a structured database row or a forgotten maintenance manual—as a mineable resource.

```mermaid
graph TD
    %% The Sentient Layer
    subgraph Prospector_Layer ["PROSPECTOR: THE SENTIENT LAYER"]
        direction TB
        Agent[Autonomous Agent]
        Graph[Knowledge Graph]
        Search[Semantic Search]
        Alerts[Governance Alerts]
        
        Agent <--> Graph
        Graph <--> Search
        Agent --> Alerts
    end

    %% The Connection Layer
    subgraph Connectors ["Ingestion & Normalization"]
        SQL_Conn[SQL Connectors]
        Doc_Conn[Document Parsers]
        Log_Conn[Log Streamers]
        Code_Conn[Code Analyzers]
    end

    %% The Data Mine
    subgraph Data_Mine ["THE CORPORATE DATA MINE"]
        direction TB
        
        subgraph Structured ["Structured Bedrock (Systems of Record)"]
            direction TB
            subgraph LOB_Retail ["LOB: Retail Banking"]
                Domain_Acc["Domain: Accounts"]
                System_Core["System: Core Banking DB"]
                System_Ledger["System: General Ledger"]
                
                Domain_Acc --> System_Core
                Domain_Acc --> System_Ledger
            end
            
            subgraph LOB_Invest ["LOB: Investment"]
                Domain_Trade["Domain: Trading"]
                System_Order["System: Order Management DB"]
                
                Domain_Trade --> System_Order
            end
        end

        subgraph Unstructured ["Unstructured Veins (Knowledge)"]
            direction TB
            subgraph Documents
                Design[Design Docs]
                Maint[Maintenance Manuals]
                Biz[Business Requirements]
                PDFs[Contracts & PDFs]
            end
            
            subgraph Telemetry
                SysLogs[System Logs / Splunk]
                Trace[App Traces / Datadog]
            end
            
            subgraph Implementation
                Code[Source Code / Git]
                Config[YAML / Terraform]
            end
        end
    end

    %% Connections
    SQL_Conn ==> System_Core
    SQL_Conn ==> System_Ledger
    SQL_Conn ==> System_Order
    
    Doc_Conn -.-> Design
    Doc_Conn -.-> Biz
    Doc_Conn -.-> Maint
    
    Log_Conn -.-> SysLogs
    Code_Conn -.-> Code

    %% Flow up to Prospector
    Connectors ==> Prospector_Layer
    
    %% Styling
    classDef layer fill:#0f172a,stroke:#fff,stroke-width:2px;
    classDef miner fill:#1e293b,stroke:#FFD700,stroke-width:2px;
    classDef resource fill:#334155,stroke:#94a3b8,stroke-width:1px;
    
    class Prospector_Layer,Data_Mine layer;
    class Structured,Unstructured miner;
    class System_Core,System_Ledger,System_Order,Design,Maint,Biz,SysLogs,Code resource;
    
    style Prospector_Layer fill:#000,stroke:#FFD700,stroke-width:4px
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
