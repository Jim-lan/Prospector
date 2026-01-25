# Discovery Workflow Design

## Database Discovery & Knowledge Graph Construction

This diagram illustrates the flow from initial database connection to the generation of a semantic knowledge graph. It distinguishes between the "hard" structure derived from DDL (schema definitions) and the "soft" insights derived from actual data analysis.

```mermaid
graph TD
    %% Nodes
    DB[(Target Database)]
    
    subgraph "Ingestion Layer"
        C[Connector]
        P[Parser]
    end

    subgraph "Core Structure (DDL/Static)"
        direction TB
        S[Schema Definition]
        T[Tables]
        FK[Foreign Keys]
        S --> T
        T --> FK
    end

    subgraph "Data Discovery (Dynamic/Logic)"
        direction TB
        D[Data Samples]
        V[Value Distribution]
        J[Implied Joins]
        PII[PII Detection]
        
        D --> V
        D --> PII
        V --> J
    end
    
    subgraph "Knowledge Graph"
        KG_N(Nodes)
        KG_E(Edges)
    end
    
    %% Core Flow - DDL (Blue Lines)
    DB ==>|Read Metadata| C
    C ==>|Raw SQL| P
    P ==>|Extract| S
    FK ==>|Defines| KG_E
    T ==>|Becomes| KG_N
    
    %% secondary Flow - Data (Gold/Dashed Lines)
    DB -.->|Sample Rows| D
    J -.->|Inferred Relationship| KG_E
    PII -.->|Sensitive Tag| KG_N
    
    %% Styling
    linkStyle 0,1,2,3,4 stroke:#00F0FF,stroke-width:2px;
    linkStyle 5,6,7 stroke:#FFD700,stroke-width:2px,stroke-dasharray: 5 5;
    
    style DB fill:#1e293b,stroke:#fff,stroke-width:2px
    style S fill:#0f172a,stroke:#00F0FF,stroke-width:2px
    style J fill:#0f172a,stroke:#FFD700,stroke-width:2px,stroke-dasharray: 5 5
```

### Legend
- **<span style="color:#00F0FF">Blue Solid Lines</span>**: Represents **Explicit Structure**. This is truth defined by the database schema (DDL). It is deterministic and 100% accurate to the definition.
- **<span style="color:#FFD700">Gold Dashed Lines</span>**: Represents **Discovered Logic**. This is insight derived from analyzing the actual data content. It reveals how the data is *actually* used, which may differ from or extend the strict schema definition (e.g., a shared 'user_id' string column between two tables that have no formal foreign key constraint).
