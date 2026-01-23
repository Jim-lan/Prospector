# 4. The "Shared Skills" Stratum (Global PII Masker)

Date: 2026-01-20

## Status
Accepted

## Context
The "Configurable PII Masking" project and "Prospector" both required identical masking logic. Having `core/security` inside Prospector created code duplication and drift.

## Decision
Extract PII logic to `~/ai_projects/shared_skills/pii_masker` and link as a **Git Submodule**.

## Consequences
*   **Pros**: Prospector is now part of a "Skill Ecosystem". Improvements in PII masking (e.g. `mask_document_data`) are instantly available to other projects.
*   **Cons**: Dev workflow requires `git submodule update`.
