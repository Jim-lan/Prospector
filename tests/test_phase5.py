import sys
import os
import json

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from skills.pii_masker.scripts.masker import PIIMasker

def test_pii_harvest_scrub():
    print("--- Starting Test: Phase 5 (PII Masking) ---")
    
    # 1. Setup Complex Data (JSON format behaving like a parsed PDF)
    # Scenario:
    # - Header has "Annual Report for Jane Armstrong" (No label, hard to catch)
    # - Body has "Investor: Jane Armstrong" (Anchor 'Investor: ' makes this easy to catch)
    # - Table has a column "Beneficiary Name" with "Bob Smith" (Column header makes this easy)
    # - Footer has "Bob Smith 2025" (No label)
    
    complex_doc = {
        "pages": [
            {
                "text": "CONFIDENTIAL\nAnnual Report for Jane Armstrong\n\nInvestor: Jane Armstrong\nAccount: 123-456\nPhone: 555-0199",
                "tables": [
                    [
                        ["ID", "Beneficiary Name", "Value"],
                        ["001", "Bob Smith", "$500"],
                        ["002", "Alice Jones", "$900"],
                        ["003", "Charlie Brown", "$150"],
                        ["004", "David Wilson", "$2000"],
                        ["005", "Eva Green", "$300"],
                        ["006", "Frank White", "$400"],
                        ["007", "Grace Hall", "$600"],
                        ["008", "Henry Ford", "$700"],
                        ["009", "Ivy Clark", "$800"],
                        ["010", "Jack Ryan", "$100"]
                    ]
                ]
            },
            {
                "text": "Secondary Report Section. Reviewing portfolio for Client: Sarah Connor.",
                "tables": [
                    [
                        ["Account ID", "Client Name", "Status"],
                        ["A-999", "Sarah Connor", "Active"],
                        ["B-888", "Kyle Reese", "Inactive"]
                    ]
                ]
            },
            {
                "text": "Footer: Report generated for Bob Smith and Sarah Connor. All rights reserved. Verified by Jack Ryan."
            }
        ]
    }
    
    print("Input Data:")
    print(json.dumps(complex_doc, indent=2))
    
    # 2. Initialize Masker
    masker = PIIMasker(config={
        "include_anchors": ["Investor"],
        "pii_columns": ["beneficiary", "client name"]
    })
    
    # 3. Apply Masking
    masked_doc = masker.mask_json(complex_doc)
    
    print("\nMasked Data:")
    print(json.dumps(masked_doc, indent=2))
    
    # 4. Assertions
    page1_text = masked_doc["pages"][0]["text"]
    page2_text = masked_doc["pages"][1]["text"]
    footer_text = masked_doc["pages"][2]["text"]
    
    # Check 1: Jane Armstrong masked (Anchor)
    if "Jane Armstrong" not in page1_text and "[PERSON_" in page1_text:
        print("✅ SUCCESS: 'Jane Armstrong' scrubbed (Anchor).")
    else:
        print("❌ FAILURE: 'Jane Armstrong' NOT scrubbed.")

    # Check 2: Bob Smith masked (Table 1 Column) in Footer
    if "Bob Smith" not in footer_text and "[PERSON_" in footer_text:
         print("✅ SUCCESS: 'Bob Smith' scrubbed from Footer (Table 1 Source).")
    else:
         print("❌ FAILURE: 'Bob Smith' visible in Footer.")

    # Check 3: Jack Ryan masked (Table 1 Row 10) in Footer
    if "Jack Ryan" not in footer_text and "[PERSON_" in footer_text:
         print("✅ SUCCESS: 'Jack Ryan' (Row 10) scrubbed from Footer.")
    else:
         print("❌ FAILURE: 'Jack Ryan' visible in Footer.")

    # Check 4: Sarah Connor masked (Table 2 Column) in Footer
    if "Sarah Connor" not in footer_text and "[PERSON_" in footer_text:
         print("✅ SUCCESS: 'Sarah Connor' scrubbed from Footer (Table 2 Source).")
    else:
         print("❌ FAILURE: 'Sarah Connor' visible in Footer.")

    # Check 5: Kyle Reese inside Table 2
    table2 = masked_doc["pages"][1]["tables"][0]
    if "Kyle Reese" not in str(table2):
        print("✅ SUCCESS: 'Kyle Reese' masked inside Table 2.")
    else:
        print("❌ FAILURE: 'Kyle Reese' visible inside Table 2.")

if __name__ == "__main__":
    test_pii_harvest_scrub()
