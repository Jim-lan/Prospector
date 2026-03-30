# 12. Legacy Policy Connector and Skill-Oriented API Orchestration

Date: 2026-03-30

## Status
Accepted

## Context
Prospector needs to support enterprise workflows where user requests are expressed in natural language and must be resolved into backend legacy system calls.
One such workflow requires passing a policy id to a legacy policy system, retrieving detailed policy information, and returning a normalized response to the user.

## Decision
Implement a dedicated legacy connector and skill module for policy lookups.

1. Add `core/connectors/policy_api.py` as a reusable adapter for legacy policy systems.
2. Add a local skill at `skills/policy_fetcher/` with a `SKILL.yaml` manifest and `scripts/policy_fetcher.py` implementation.
3. Extend `ProspectorAgent` to:
   * infer legacy policy lookup intent from user text,
   * extract policy ids from free text,
   * route requests to the policy_fetcher skill,
   * normalize and consolidate the final result.
4. Add FastAPI endpoints in `server/main.py` to expose:
   * `POST /api/agent/execute` for natural-language request execution,
   * `POST /api/legacy/policy` for direct policy lookups.
5. Persist lookup findings into the existing knowledge engine store for traceability.

## Consequences
* Pros:
  - Enables enterprise-style conversational request handling over legacy systems.
  - Keeps legacy API integration modular and isolated behind a connector API.
  - Leverages the existing skill loader model so policy logic is reusable and testable.
  - Supports both natural-language routing and explicit policy-id endpoints.
* Cons:
  - Adds a new skill dependency to the repository.
  - Requires maintaining connector normalization logic as legacy payloads evolve.
  - Natural-language intent routing must be kept simple to avoid misclassification.
* Mitigations:
  - Keep `PolicyAPIConnector` adapter-specific and isolated from agent logic.
  - Add dedicated unit tests for connector, skill, and agent routing.
  - Log policy lookup results and normalized output in the knowledge store.
