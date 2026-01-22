import re
import hashlib
import json
from typing import List, Dict, Any, Set

class PIIMasker:
    def __init__(self, config: Dict[str, Any] = None):
        import yaml
        import os
        
        # 1. Load Hard defaults (Fallbacks)
        self.include_anchors = ["client", "investor", "customer", "name", "beneficiary"]
        self.pii_columns = ["address", "formatted_name", "first_name", "last_name", "street", "phone", "email", "sin", "ssn"]
        self.patterns = {
            'EMAIL': r'\b[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Z|a-z]{2,}\b',
            'PHONE': r'\b(?:\+?1[-.]?)?(?:\(?\d{3}\)?[-.\s]?)?\d{3}[-.\s]?\d{4}\b',
            'SIN': r'\b\d{3}[-\s]?\d{3}[-\s]?\d{3}\b'
        }

        # 2. Load YAML Config if exists
        config_path = os.path.join(os.path.dirname(__file__), "pii_config.yaml")
        if os.path.exists(config_path):
            with open(config_path, "r") as f:
                yaml_config = yaml.safe_load(f) or {}
                # Update Defaults with YAML
                if "include_anchors" in yaml_config:
                    self.include_anchors = [x.lower() for x in yaml_config["include_anchors"]]
                if "pii_columns" in yaml_config:
                    self.pii_columns = [x.lower() for x in yaml_config["pii_columns"]]
                if "patterns" in yaml_config:
                    for k, v in yaml_config["patterns"].items():
                        self.patterns[k] = v

        # 3. Override with Runtime Config (Highest Priority)
        if config:
            if "include_anchors" in config:
                self.include_anchors = [x.lower() for x in config["include_anchors"]]
            if "pii_columns" in config:
                self.pii_columns = [x.lower() for x in config["pii_columns"]]
            if "patterns" in config:
                 for k, v in config["patterns"].items():
                    self.patterns[k] = v


    def _get_consistent_token(self, value: str, type_prefix: str) -> str:
        """Generates a deterministic hash token for a value."""
        if not value: return value
        normalized = str(value).strip().lower()
        hash_obj = hashlib.md5(normalized.encode())
        short_hash = hash_obj.hexdigest()[:4]
        return f"[{type_prefix}_{short_hash.upper()}]"

    def _discover_anchored_names(self, text: str) -> List[str]:
        """Finds names following configured anchors (e.g. 'Investor: John Doe')."""
        discovered = []
        for anchor in self.include_anchors:
            # Look for Title Case words after "Anchor: "
            # Case insensitive match for the anchor, but capture the value
            # Only supports simple "Name Surname" pattern for now
            pattern = r'(?i)(?<=' + re.escape(anchor) + r':\s)([A-Z][a-z]+(?: [A-Z][a-z]+)+)'
            found = re.findall(pattern, text)
            discovered.extend(found)
        return discovered

    def _harvest_candidates(self, data: Dict[str, Any]) -> Set[str]:
        """Pass 1: Harvest all potential PII values from text anchors and table columns."""
        candidates = set()
        
        pages = data.get("pages", [])
        for page in pages:
            # 1. Harvest from Text Anchors
            if "text" in page:
                found = self._discover_anchored_names(page["text"])
                candidates.update(found)
            
            # 2. Harvest from Tables
            if "tables" in page:
                for table in page["tables"]:
                    if not table or len(table) < 2: continue
                    
                    headers = [str(h).lower().strip() if h else "" for h in table[0]]
                    
                    # Identify PII columns
                    target_indices = []
                    for i, h in enumerate(headers):
                        # partial match check: does 'customer name' contain 'name'?
                        if any(pc in h for pc in self.pii_columns):
                            target_indices.append(i)
                    
                    # Harvest values
                    if target_indices:
                        for row in table[1:]:
                            for idx in target_indices:
                                if idx < len(row) and row[idx]:
                                    val = str(row[idx]).strip()
                                    if len(val) > 2: # Ignore tiny fragments
                                        candidates.add(val)
        return candidates

    def mask_json(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Main entry point for "Harvest & Scrub" logic on structured document data.
        """
        # STEP 1: Harvest
        # specific PII candidates (names, addresses) found in trusted locations
        harvested_values = self._harvest_candidates(data)
        
        # Sort by length descending to mask "John Doe" before "John"
        sorted_candidates = sorted(list(harvested_values), key=len, reverse=True)
        
        # STEP 2: Global Scrub
        # Apply masking to both unstructured text and table cells
        
        # Helper to mask string
        def mask_string(text: str) -> str:
            if not text: return ""
            masked = text
            
            # 1. Apply Regex (Emails, Phones)
            for p_type, pattern in self.patterns.items():
                seen = set(re.findall(pattern, text))
                for match in seen:
                    token = self._get_consistent_token(match, p_type)
                    masked = masked.replace(match, token)
            
            # 2. Apply Harvested Candidates (Exact Match)
            for candidate in sorted_candidates:
                if candidate in masked:
                    token = self._get_consistent_token(candidate, 'PERSON') # Generic PERSON tag for name/address
                    masked = masked.replace(candidate, token)
            return masked

        # Apply to pages
        for page in data.get("pages", []):
            # Mask Text Blob
            if "text" in page:
                page["text"] = mask_string(page["text"])
            
            # Mask Tables
            if "tables" in page:
                new_tables = []
                for table in page["tables"]:
                    new_table = []
                    # Header row (keep as is? usually safe, but check config if needed. keeping safe for now)
                    if table:
                        new_table.append(table[0]) 
                        
                        for row in table[1:]:
                            new_row = [mask_string(str(cell)) if cell else "" for cell in row]
                            new_table.append(new_row)
                    new_tables.append(new_table)
                page["tables"] = new_tables
                
        return data

    def mask_text_only(self, text: str) -> str:
        """For simple text files without table structure."""
        # Just use anchors + regex
        candidates = self._discover_anchored_names(text)
        sorted_candidates = sorted(list(set(candidates)), key=len, reverse=True)
        
        masked = text
        for p_type, pattern in self.patterns.items():
            seen = set(re.findall(pattern, text))
            for match in seen:
                token = self._get_consistent_token(match, p_type)
                masked = masked.replace(match, token)
        
        for candidate in sorted_candidates:
            if candidate in masked:
                token = self._get_consistent_token(candidate, 'PERSON')
                masked = masked.replace(candidate, token)
                
        return masked
