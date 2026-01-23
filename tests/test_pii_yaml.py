import sys
import os
import shutil

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from skills.pii_masker.scripts.masker import PIIMasker

def test_yaml_config_loading():
    print("--- Starting Test: YAML Config Loading ---")
    
    # 1. Initialize without runtime config
    masker = PIIMasker()
    
    # 2. Assert values from pii_config.yaml are present
    print("Loaded Anchors:", masker.include_anchors)
    print("Loaded Columns:", masker.pii_columns)
    
    # YAML has "beneficiary" and "client name" which were NOT in the hardcoded defaults initially
    # but I added them to the YAML file in the previous step.
    
    if "beneficiary" in masker.include_anchors:
        print("✅ SUCCESS: Found 'beneficiary' in anchors (Loaded from YAML).")
    else:
        print("⚠️ NOTE: 'beneficiary' is configured as an ANCHOR in YAML file check?")
        
    # Wait, in the YAML file:
    # include_anchors: - "Client" ... "Beneficiary"
    # pii_columns: ... "beneficiary" ... "client name"
    
    if "beneficiary" in masker.include_anchors:
         print("✅ SUCCESS: Found 'beneficiary' in anchors (Loaded from YAML).")
    else:
         print(f"❌ FAILURE: 'beneficiary' missing from anchors. Loaded: {masker.include_anchors}")

    if "client name" in masker.pii_columns:
         print("✅ SUCCESS: Found 'client name' in columns (Loaded from YAML).")
    else:
         print(f"❌ FAILURE: 'client name' missing from columns. Loaded: {masker.pii_columns}")

if __name__ == "__main__":
    test_yaml_config_loading()
