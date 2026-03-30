# Risk Assessment & Mitigation Strategy

This document captures the key architectural risks identified during the design phase and the strategies to mitigate them. It serves as a guide for decision-making during implementation.

## 1. Dynamic Skill Loading Complexity
**Risk**: "Dynamic Skill Loading" (contextually "equipping" tools) is extremely difficult to implement reliably. Agents may choose the wrong skill, fail to switch, or encounter conflicts.
**Mitigation Strategy**:
-   **Static Decision Tree (v1)**: Instead of a fully dynamic choice, implement a hardcoded router (e.g., LangGraph branching) based on intent classification:
    -   *Structure Q* -> Lantern
    -   *Data Retrieval Q* -> Pickaxe
    -   *Anomaly Q* -> Pan
    -   *Report Q* -> Assayer
-   **Explicit Handoffs**: Skills will return control to the Miner with a clear "Status" object, preventing the agent from getting stuck inside a skill.

## 2. "Shadow Mapping" Scope Creep
**Risk**: The "Lantern" skill (metadata crawling + lineage) is overly ambitious for a v1. Enterprise metadata is messy, incomplete, and difficult to infer across heterogeneous systems.
**Mitigation Strategy**:
-   **Phased Implementation**:
    -   *Phase 1*: Basic schema discovery (list tables/columns).
    -   *Phase 2*: Shallow table relationships (Foreign Keys + Naming Conventions).
    -   *Phase 3*: Full lineage/Shadow Map only after core value is proven.
-   **Ignore PII Initially**: decouple PII detection from the structural mapping to reduce complexity.

## 3. "Vein Tracing" Query Explosion
**Risk**: Automatically generating follow-up queries based on "interesting" data can lead to infinite loops, performance degradation, and irrelevant data retrieval.
**Mitigation Strategy**:
-   **Strict Limits**: Hard cap of 1-2 automatic follow-up hops.
-   **Confidence Thresholds**: Only trigger auto-exploration if confidence > 0.85.
-   **Human-in-the-Loop**: "Ask user to dig deeper" default behavior rather than auto-digging.

## 4. "Nugget Classifier" Over-Engineering
**Risk**: Using a trained ML model to classify data value ("Dust vs. Gold") is overkill for the initial prototype and adds unnecessary MLOps complexity.
**Mitigation Strategy**:
-   **Heuristic Scoring**: Start with rule-based scoring:
    -   *Keyword match* (e.g., "Error", "Exception", "Q4 Revenue").
    -   *Recency* (newer = higher score).
    -   *Severity* (logs with level=ERROR).
-   **Defer ML**: Only introduce a trained classifier once a labeled dataset is naturally collected from user feedback.

## 5. State Management & Memory
**Risk**: The current design is largely stateless, which limits the system's ability to learn from past interactions or recall previous insights.
**Mitigation Strategy**:
-   **Vector Memory**: Integrate a lightweight Vector Store (e.g., ChromaDB, DuckDB with extensions) to store:
    -   Past User Queries & Answers.
    -   Generated Reports.
    -   Successful Query Patterns.

## 6. Context Window Overflow (Manifest Bloat)
**Risk**: In large enterprises, the "Skills Manifest" or data context injected into the prompt might exceed the context window, causing the agent to hallucinate or crash.
**Mitigation Strategy**:
-   **RAG for Skills**: Instead of injecting *all* skills/tables, use a vector lookup to retrieve only the top-k relevant tools/tables for the current user query.
-   **Compression**: Summarize large schemas into "Semantic Signatures" rather than full DDL dumps.

## 7. Model Drift (Nugget Classifier)
**Risk**: If we use a trained model for the "Nugget Classifier", its accuracy will degrade as enterprise data patterns change (e.g., new error formats).
**Mitigation Strategy**:
-   **Continuous Learning Pipeline**: The "Human-in-the-Loop" feedback (approving/rejecting nuggets) will automatically tag examples for nightly re-training/fine-tuning.
-   **Drift Monitoring**: Alert if the "Gold Rate" (percentage of items flagged as valuable) deviates significantly from the 30-day moving average.

## 8. Privacy Leakage (Stakeholder Mapping)
**Risk**: The "Stakeholder Mapping" or Graph features might inadvertently reveal sensitive organizational structures or relationships to unauthorized users.
**Mitigation Strategy**:
-   **RBAC Filters**: Apply Row-Level Security (RLS) to the Knowledge Graph nodes based on the viewing user's permissions.
-   **Anonymization**: By default, mask exact employee names in graph visualizations unless explicitly unmasked by a privileged user.

## 9. Frontend Performance (Animation Heaviness)
**Risk**: The "Digital Alchemy" rich 3D/Parallax animations might cause slow load times or jank on enterprise laptops/mobile devices.
**Mitigation Strategy**:
-   **Progressive Enhancement**: Detect device capability (GPU) and serve a static/simplified version of the "Miner" visual for low-power devices.
-   **Lazy Loading**: Only load heavy 3D assets when they scroll into view.
