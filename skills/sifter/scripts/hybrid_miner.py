import sys
import os
import logging
from typing import Optional

# Setup Logging
logger = logging.getLogger("Sifter")

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))

# Import PII Masker (Shared Submodule)
try:
    from skills.pii_masker.scripts.masker import PIIMasker
except ImportError:
    # Fallback/Mock for environments where submodule failed
    logger.warning("Could not import PIIMasker from skills.pii_masker. Using dummy.")
    class PIIMasker:
        def mask_text_only(self, t): return t

# Import AI Libraries (Lazy load to prevent startup crash if deps missing)
try:
    from langchain_community.llms import Ollama
    from google.generativeai import GenerativeModel
    HAS_AI = True
except ImportError:
    HAS_AI = False
    logger.warning("AI libraries (ollama, google-generativeai) not found. Skill will be limited.")

# 1. Setup Tools (Global for caching)
masker = PIIMasker()
local_llm = None
cloud_model = None

def _initialize_ai():
    global local_llm, cloud_model
    if not HAS_AI: return
    
    if not local_llm:
        # Connect to Ollama (Gemma 2)
        local_llm = Ollama(model="gemma2", base_url="http://localhost:11434")
        
    if not cloud_model:
        # Connect to Gemini
        # Note: In production, ensure GOOGLE_API_KEY is set in env
        cloud_model = GenerativeModel("gemini-1.5-pro") # Using 1.5 Pro as safe default

def mine_data_hybrid(raw_log_chunk: str) -> str:
    """
    Analyzes a log chunk using the 'Funnel' filtering strategy.
    Flow: PII Masking -> Local Sift (Ollama) -> Cloud Analysis (Gemini)
    """
    _initialize_ai()
    
    # PHASE 1: Deterministic Security (CPU)
    # 100% reliable, essentially free
    # Remove names, emails, phones before AI sees it
    safe_chunk = masker.mask_text_only(raw_log_chunk)
    
    if not HAS_AI:
        return f"[Error] AI dependencies missing. Masked content: {safe_chunk[:100]}..."

    # PHASE 2: Semantic Sifting (Local AI)
    # "The Pan" - Filters noise contextually
    try:
        logger.info("--- Sifting locally (Gemma)... ---")
        sifting_prompt = f"Analyze this log. Discard 'INFO' and routine 'HEALTH CHECKS'. Return only ERROR/WARN blocks:\n{safe_chunk}"
        # .invoke or .generate depending on LC version, .invoke is safe
        filtered_data = local_llm.invoke(sifting_prompt)
    except Exception as e:
        # Fallback if Ollama is down
        return f"[Error] Local Sift failed (Ollama not running?): {e}"
    
    # Intelligent Gate: If filtered data is empty or trivial, stop.
    if len(filtered_data.strip()) < 10 or "no error" in filtered_data.lower():
        return "Clean chunk. No critical errors found."

    # PHASE 3: High-Level Reasoning (Cloud AI)
    # "The Miner" - Root Cause Analysis
    try:
        logger.info("--- Found Nuggets! Sending to Cloud (Gemini)... ---")
        analysis_prompt = f"You are a Senior SRE. Analyze these error patterns and suggest a root cause:\n{filtered_data}"
        
        response = cloud_model.generate_content(analysis_prompt)
        return response.text
    except Exception as e:
        return f"[Error] Cloud Analysis failed: {e}"
