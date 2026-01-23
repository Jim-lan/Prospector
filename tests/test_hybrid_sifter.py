import sys
import os
import unittest
from unittest.mock import MagicMock, patch

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

# We need to mock the imports BEFORE importing the module under test
# because the module tries to import them at top level or inside functions
sys.modules['langchain_community'] = MagicMock()
sys.modules['langchain_community.llms'] = MagicMock()
sys.modules['google.generativeai'] = MagicMock()

# Now import the module
from skills.sifter.scripts import hybrid_miner

class TestHybridSifter(unittest.TestCase):
    
    def setUp(self):
        # Reset the global variables in the module to ensure independent tests
        hybrid_miner.local_llm = None
        hybrid_miner.cloud_model = None
        hybrid_miner.HAS_AI = True # Force True to test logic
        
    @patch('skills.sifter.scripts.hybrid_miner.Ollama')
    @patch('skills.sifter.scripts.hybrid_miner.GenerativeModel')
    def test_funnel_flow(self, MockGenModel, MockOllama):
        """test that data flows: Raw -> Masker -> Local -> Cloud"""
        
        # 1. Setup Mocks
        mock_ollama_instance = MockOllama.return_value
        mock_cloud_instance = MockGenModel.return_value
        
        # Local AI returns "ERROR found" (triggering cloud)
        mock_ollama_instance.invoke.return_value = "CRITICAL ERROR detected in logs."
        
        # Cloud AI returns "Root Cause Analysis"
        mock_cloud_result = MagicMock()
        mock_cloud_result.text = "Root Cause: Database Lock"
        mock_cloud_instance.generate_content.return_value = mock_cloud_result
        
        # 2. Input Data with PII
        raw_log = "Error for Customer: John Doe at 10:00 PM."
        
        # 3. Execute
        result = hybrid_miner.mine_data_hybrid(raw_log)
        
        # 4. Verifications
        
        # Check Final Result
        self.assertEqual(result, "Root Cause: Database Lock")
        
        # Check PII Masking (The most critical part)
        # The prompt sent to Ollama should NOT contain "John Doe"
        # It should contain the Masked Token (e.g. [PERSON_...])
        call_args = mock_ollama_instance.invoke.call_args
        prompt_sent_to_local = call_args[0][0]
        
        print(f"\nPrompt sent to Local AI:\n{prompt_sent_to_local}")
        
        self.assertNotIn("John Doe", prompt_sent_to_local)
        self.assertIn("[PERSON_", prompt_sent_to_local)
        
        # Check that Cloud was called
        mock_cloud_instance.generate_content.assert_called_once()
        print("✅ PII was masked before Local AI saw it.")
        print("✅ Local AI output triggered Cloud AI.")
        
    @patch('skills.sifter.scripts.hybrid_miner.Ollama')
    @patch('skills.sifter.scripts.hybrid_miner.GenerativeModel')
    def test_early_exit(self, MockGenModel, MockOllama):
        """test that if Local AI says 'Clean', Cloud is NOT called"""
        
        mock_ollama_instance = MockOllama.return_value
        mock_cloud_instance = MockGenModel.return_value
        
        # Local AI returns "No critical errors"
        mock_ollama_instance.invoke.return_value = "No errors found."
        
        result = hybrid_miner.mine_data_hybrid("Just some info logs.")
        
        self.assertIn("Clean chunk", result)
        
        # Cloud should NOT be called
        mock_cloud_instance.generate_content.assert_not_called()
        print("\n✅ Local AI filtered the noise. Cloud AI was NOT called (Cost Saved).")

if __name__ == '__main__':
    unittest.main()
