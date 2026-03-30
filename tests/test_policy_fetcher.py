import os
import sys
import pytest

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.agent import ProspectorAgent
from core.connectors.policy_api import PolicyAPIConnector


def test_policy_api_connector_returns_known_policy():
    connector = PolicyAPIConnector()
    result = connector.fetch_policy_details("POL123456")

    assert result["policy_id"] == "POL123456"
    assert result["policy_holder"] == "Acme Corporation"
    assert result["coverage_type"] == "General Liability"
    assert result["legacy_payload"]["status"] == "Active"


def test_policy_api_connector_normalizes_numeric_policy_id():
    connector = PolicyAPIConnector()
    result = connector.fetch_policy_details("123456")
    assert result["policy_id"] == "POL123456"


def test_policy_api_connector_raises_for_unknown_policy():
    connector = PolicyAPIConnector()
    with pytest.raises(ValueError, match="not found"):
        connector.fetch_policy_details("POL000000")


def test_policy_fetcher_skill_via_agent():
    agent = ProspectorAgent(base_path=os.getcwd())
    agent.equip_skill("policy_fetcher")

    result = agent.use_tool("fetch_policy_details", policy_id="POL987654")
    assert result["policy_id"] == "POL987654"
    assert result["policy_holder"] == "Wayne Enterprises"
    assert result["coverage_type"] == "Cyber Liability"
