import logging
import re
from typing import Dict, Any

logger = logging.getLogger("PolicyAPIConnector")

class LegacySystemError(Exception):
    pass

class PolicyAPIConnector:
    """Adapter for legacy policy systems.

    This connector is intentionally lightweight and stubbed for the
    enterprise skeleton. It normalizes legacy policy payloads into a
    canonical policy object.
    """

    def __init__(self, base_url: str = None, auth_token: str = None):
        self.base_url = base_url
        self.auth_token = auth_token
        self._mock_policy_db = {
            "POL123456": {
                "policy_id": "POL123456",
                "status": "Active",
                "holder": "Acme Corporation",
                "coverage": "General Liability",
                "premium": 2460.00,
                "effective_date": "2024-01-01",
                "expiry_date": "2025-01-01",
                "beneficiaries": [
                    {"name": "Acme Holdings", "share": "100%"}
                ]
            },
            "POL987654": {
                "policy_id": "POL987654",
                "status": "Expired",
                "holder": "Wayne Enterprises",
                "coverage": "Cyber Liability",
                "premium": 1399.50,
                "effective_date": "2023-03-01",
                "expiry_date": "2024-03-01",
                "beneficiaries": [
                    {"name": "Wayne Foundation", "share": "100%"}
                ]
            }
        }

    def _normalize_policy_id(self, policy_id: str) -> str:
        if not policy_id or not isinstance(policy_id, str):
            raise ValueError("Policy ID must be a non-empty string.")

        cleaned = re.sub(r"[^A-Za-z0-9]", "", policy_id).upper()
        if not cleaned:
            raise ValueError("Policy ID is invalid after normalization.")

        if not cleaned.startswith("POL"):
            cleaned = f"POL{cleaned}"

        return cleaned

    def fetch_policy_details(self, policy_id: str) -> Dict[str, Any]:
        normalized_id = self._normalize_policy_id(policy_id)
        logger.info(f"Fetching policy details for {normalized_id}")

        policy_payload = self._mock_policy_db.get(normalized_id)
        if policy_payload is None:
            raise ValueError(f"Policy '{policy_id}' was not found in the legacy system.")

        return self._normalize_response(policy_payload)

    def _normalize_response(self, payload: Dict[str, Any]) -> Dict[str, Any]:
        return {
            "policy_id": payload["policy_id"],
            "status": payload["status"],
            "policy_holder": payload["holder"],
            "coverage_type": payload["coverage"],
            "premium_amount": payload["premium"],
            "effective_date": payload["effective_date"],
            "expiry_date": payload["expiry_date"],
            "beneficiaries": payload.get("beneficiaries", []),
            "legacy_payload": payload,
        }
