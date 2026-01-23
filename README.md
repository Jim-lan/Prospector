# Project Prospector

**"Stop Digging. Start Mining."**

Project Prospector is an autonomous, agentic AI system designed to mine enterprise data for high-value insights. Instead of just moving dirt around (ETL), Prospector acts as an intelligent "Gold Miner," dynamically equipping specific capabilities ("Skills") to explore, extract, refine, and appraise data from diverse enterprise sources.

## Core Architecture

Prospector uses a **Dynamic Agentic Architecture** consisting of:

-   **The Miner**: The core autonomous agent that orchestrates the mining process.
-   **The Skills Box**: A modular system where capabilities (Lantern, Pickaxe, Pan, Assayer) are loaded on demand.
-   **The Mine**: Read-only connectors to enterprise data sources (SQL, Logs, Docs).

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
