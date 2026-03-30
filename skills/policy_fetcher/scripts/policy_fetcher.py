import sys
import os
import logging

# Add project root path so skill scripts can import core modules consistently.
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

from core.connectors.policy_api import PolicyAPIConnector

logger = logging.getLogger("PolicyFetcher")


def fetch_policy_details(policy_id: str):
    """Fetch policy details from a legacy policy connector."""
    if not policy_id:
        raise ValueError("policy_id is required")

    connector = PolicyAPIConnector()
    policy_data = connector.fetch_policy_details(policy_id)

    output = {
        "policy_id": policy_data["policy_id"],
        "policy_holder": policy_data["policy_holder"],
        "coverage_type": policy_data["coverage_type"],
        "premium_amount": policy_data["premium_amount"],
        "effective_date": policy_data["effective_date"],
        "expiry_date": policy_data["expiry_date"],
        "beneficiaries": policy_data["beneficiaries"],
        "legacy_source": "policy_api",
    }

    logger.info(f"PolicyFetcher returning normalized policy details for {policy_id}")
    return output
