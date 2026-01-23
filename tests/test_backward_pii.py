import sys
import os

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from skills.pii_masker.scripts.masker import PIIMasker

def test_backward_masking():
    print("--- Starting Test: Backward Masking ---")
    
    # 1. Setup Data
    # "John Doe" appears at the START (Line 1) without any label.
    # "John Doe" appears at the END (Line 5) with the 'Investor:' anchor.
    text = """
    Hello, John Doe.
    This is a confidential report.
    We are reviewing the portfolio.
    
    Signed,
    Investor: John Doe
    """
    
    print("Input Text:")
    print(text)
    
    # 2. Apply Masker
    masker = PIIMasker()
    clean_text = masker.mask_text_only(text)
    
    print("\nMasked Text:")
    print(clean_text)
    
    # 3. Verification
    # We expect the FIRST "John Doe" to be masked, because we harvested him from the LAST line.
    
    if "John Doe" not in clean_text:
        print("✅ SUCCESS: 'John Doe' was completely wiped.")
    else:
        print("❌ FAILURE: 'John Doe' still exists.")
        
    if "Hello, [PERSON_" in clean_text:
         print("✅ SUCCESS: The first occurrence (Header) was correctly masked.")
    else:
         print("❌ FAILURE: The first occurrence was NOT masked.")

if __name__ == "__main__":
    test_backward_masking()
