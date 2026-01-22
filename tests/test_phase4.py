import sys
import os
import json

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.agent import ProspectorAgent
from core.knowledge_store import KnowledgeStore

def test_phase_4():
    print("--- Starting Test: Phase 4 (Advanced Skills) ---")
    
    agent = ProspectorAgent(base_path=os.getcwd())
    store = KnowledgeStore()
    
    # --- TEST 1: THE PAN (Log Analysis) ---
    print("\n[Test 1] The Pan: Log Analysis")
    agent.equip_skill("pan")
    
    # Generate dummy logs
    dummy_logs = """
    2024-01-01 10:00:01 ERROR Connection timeout at 192.168.1.1
    2024-01-01 10:00:02 INFO Health check passed
    2024-01-01 10:00:05 ERROR Connection timeout at 10.0.0.5
    2024-01-01 10:00:06 ERROR Connection timeout at 172.16.0.1
    2024-01-01 10:00:10 WARN High latency 500ms
    """
    
    result_pan = agent.use_tool("cluster_logs", log_content=dummy_logs)
    print(f"Log Patterns Found: {json.dumps(result_pan['patterns'], indent=2)}")
    
    if len(result_pan['patterns']) > 0:
        # Check if the "Connection timeout" pattern was found
        timeout_pattern = next((p for p in result_pan['patterns'] if "Connection timeout" in p['template']), None)
        if timeout_pattern and timeout_pattern['count'] == 3:
            print("✅ SUCCESS: Correctly clustered 3 timeouts.")
            store.save_insight("pan", "system_status", result_pan)
        else:
            print("❌ FAILURE: Incorrect clustering.")
    
    # --- TEST 2: THE ASSAYER (Forecasting) ---
    print("\n[Test 2] The Assayer: Forecasting")
    agent.equip_skill("assayer")
    
    history_data = [
        {"date": "2023-01", "value": 100},
        {"date": "2023-02", "value": 200},
        {"date": "2023-03", "value": 300},
    ]
    
    result_assayer = agent.use_tool("forecast_trends", history=history_data, months_to_project=1)
    print(f"Forecast: {json.dumps(result_assayer, indent=2)}")
    
    if result_assayer.get("analysis", {}).get("trend") == "Upward":
        projection = result_assayer['projections'][0]['predicted_value']
        # Linear regression of 100, 200, 300 next should be 400
        if 399 <= projection <= 401:
             print("✅ SUCCESS: Correctly predicted ~400.")
             store.save_insight("assayer", "investment_forecast", result_assayer)
        else:
             print(f"❌ FAILURE: Prediction off. Got {projection}, expected 400.")
    else:
        print("❌ FAILURE: Trend not detected as Upward.")

    # --- TEST 3: KNOWLEDGE STORE ---
    print("\n[Test 3] Knowledge Store Verification")
    saved_insights = store.list_insights()
    print(f"Total stored insights: {len(saved_insights)}")
    if len(saved_insights) >= 2:
        print("✅ SUCCESS: Insights persisted.")
    else:
        print("❌ FAILURE: Insights not saved.")

if __name__ == "__main__":
    test_phase_4()
