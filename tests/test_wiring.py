import sys
import os
import json

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.agent import ProspectorAgent

def test_wiring():
    print("--- Starting Test: Wiring (PII + Pan) ---")
    
    agent = ProspectorAgent(base_path=os.getcwd())
    agent.equip_skill("pan")
    
    # Input with PII
    # "Customer: John Doe" is an anchor that should trigger PII masking
    sensitive_logs = """
    2024-01-01 10:00:01 ERROR Database error for Customer: John Doe
    2024-01-01 10:00:02 ERROR Database error for Customer: Jane Smith
    2024-01-01 10:00:05 INFO Health check passed
    """
    
    # Execute Tool
    result = agent.use_tool("cluster_logs", log_content=sensitive_logs)
    
    patterns = result.get("patterns", [])
    print("Patterns Found:")
    print(json.dumps(patterns, indent=2))
    
    # Verification
    # We expect "John Doe" and "Jane Smith" to be replaced by distinct tokens
    # e.g. "ERROR Database error for Customer: [PERSON_1234]"
    
    masked_count = 0
    for p in patterns:
        template = p['template']
        if "[PERSON_" in template:
            masked_count += 1
            print(f"✅ Found masked PII in pattern: {template}")
            
    if masked_count > 0:
        print("✅ SUCCESS: PII was masked before clustering.")
    else:
        print("❌ FAILURE: No PII tokens found in patterns.")
        
if __name__ == "__main__":
    test_wiring()
