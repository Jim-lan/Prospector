# 8. Global Skill Resolution Strategy

Date: 2026-01-22

## Status
Proposed

## Context
Standard generic skills (e.g., "Superpowers" for planning, "Reviewer" for code analysis) are heavy and reusable across multiple projects. Copying them into every project (`project/skills/`) leads to:
1.  **Bloat**: Increased repository size and context usage.
2.  **Drift**: Versions getting out of sync across projects.

## Decision
Implement a **Multi-Path Skill Loader** in the Core Agent.
The `SkillLoader` will search for skills in the following priority order:
1.  **Local Project**: `./skills/{skill_name}` (Project-specific overrides).
2.  **Global Registry**: `~/.gemini/antigravity/skills/{skill_name}` (User-wide standards).

## Consequences
*   **Pros**: Reduces project weight. Centralizes management of standard skills.
*   **Cons**: Introduces an external dependency on the user's home directory state.
*   **Mitigation**: The Agent will log a clear warning if a global skill is missing.
