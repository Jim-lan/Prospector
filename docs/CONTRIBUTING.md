# Project Prospector: Engineering Governance & SOP

This document establishes the **Mandatory Development Standards** for Project Prospector. Adherence is required for all contributors.

## 1. The Design Lifecycle (Golden Rule)
**No code is written until the design is approved.**

1.  **Draft Design**: Update `docs/design/001_initial_blueprint.md` or create a new design doc.
2.  **Architecture Decision (ADR)**:
    *   If you are making a significant technical choice, you **MUST** create a new ADR in `docs/architecture_decisions/`.
    *   **Format**: Use the [Template](docs/architecture_decisions/template.md).
    *   **Naming**: `XXXX-title-kebab-case.md` (e.g., `0008-use-postgres.md`).
3.  **Review**: Get user/peer approval on the Design and ADR.
4.  **Implementation**: Only start coding after step 3.

## 2. Architecture Decision Records (ADR)
We use the **Michael Nygard** format.
*   **Location**: [`docs/architecture_decisions/`](docs/architecture_decisions/)
*   **Indicies**: `0001-record-architecture-decisions.md` is the meta-record. Start new records at the next available number.
*   **Status Lifecycle**: `Proposed` -> `Accepted` (or `Rejected`) -> `Superseded`.

## 3. Testing Pyramid
Unverified code is rejected code. System stability relies on this pyramid:

*   **Unit Tests (80%)**: `tests/unit/`. Fast, mocked, function-level.
*   **Feature Tests (15%)**: `tests/feature/`. Component-level (e.g., "Verify Pickaxe extracts SQL"). Mock external systems (Database/LLM) but test logic flow.
*   **Chaos/Stress Tests (5%)**: `tests/stress/`. Required for robustness components (Masking, Discovery). Simulate "Dirty Data" and "Legacy Schemas".

## 4. Code Standards
*   **Python**: Follow PEP8. Use Type Hints (`typing`).
*   **Project Structure**:
    *   `skills/`: Autonomous capabilities.
    *   `core/`: Shared plumbing.
    *   `web/`: Next.js Frontend.

## 5. Development Checklist
Every Pull Request / Task Verification MUST confirm:
- [ ] Design Document Updated?
- [ ] ADR Created/Updated?
- [ ] Unit Tests Passed?
- [ ] Feature/Stress Tests Verification?
