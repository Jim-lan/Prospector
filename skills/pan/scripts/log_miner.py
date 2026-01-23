import re
import sys
import os
from typing import Dict, List, Any
from collections import Counter

# Add project root to path to allow importing core
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../..')))
from skills.pii_masker.scripts.masker import PIIMasker

def cluster_logs(log_content: str) -> Dict[str, Any]:
    """
    Analyzes a raw log string and groups similar lines into patterns.
    
    Args:
        log_content (str): The massive string of log data.
        
    Returns:
        Dict: Contains 'patterns' (list of {template, count}) and 'total_lines'.
    """
    # 1. SECURITY: Apply PII Masking First
    # This ensures that names/emails are masked BEFORE we try to group them.
    masker = PIIMasker()
    # Use config from core/security/pii_config.yaml automatically
    secure_content = masker.mask_text_only(log_content)
    
    lines = secure_content.strip().split('\n')
    total_lines = len(lines)
    
    # Regex masks for common variable parts
    # 1. Timestamps (ISO8601, various formats)
    # 2. IP Addresses
    # 3. Hex IDs / UUIDs
    # 4. Generic numbers
    
    patterns = []
    
    for line in lines:
        if not line.strip():
            continue
            
        masked_line = line
        
        # Mask Timestamps (Simple approach: looking for date-like structures)
        masked_line = re.sub(r'\d{4}-\d{2}-\d{2}[T ]\d{2}:\d{2}:\d{2}(?:\.\d+)?Z?', '<TIME>', masked_line)
        
        # Mask IP Addresses
        masked_line = re.sub(r'\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b', '<IP>', masked_line)
        
        # Mask GUIDs/Hashes (hex strings > 8 chars)
        masked_line = re.sub(r'\b[a-fA-F0-9]{8,}\b', '<ID>', masked_line)
        
        # Mask remaining explicit numbers (to generalize "Error 500" vs "Error 503" if desired, 
        # but sometimes error codes are important. Let's mask only isolated numbers)
        masked_line = re.sub(r'\b\d+\b', '<NUM>', masked_line)
        
        patterns.append(masked_line.strip())
        
    # Count Patterns
    counter = Counter(patterns)
    
    # Sort by frequency
    sorted_patterns = [
        {"template": template, "count": count, "percentage": round((count / total_lines) * 100, 2)} 
        for template, count in counter.most_common()
    ]
    
    return {
        "total_lines": total_lines,
        "unique_patterns": len(sorted_patterns),
        "patterns": sorted_patterns[:10] # Return top 10
    }
