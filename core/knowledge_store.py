import json
import os
import time
from typing import Dict, Any, List

class KnowledgeStore:
    def __init__(self, storage_dir: str = "core/data"):
        self.storage_dir = storage_dir
        self.file_path = os.path.join(storage_dir, "knowledge_base.json")
        self._ensure_storage()

    def _ensure_storage(self):
        if not os.path.exists(self.storage_dir):
            os.makedirs(self.storage_dir)
        if not os.path.exists(self.file_path):
            with open(self.file_path, 'w') as f:
                json.dump({"insights": []}, f)

    def save_insight(self, source_skill: str, insight_type: str, content: Dict[str, Any]):
        """Persists a mined insight."""
        new_insight = {
            "id": f"{source_skill}-{int(time.time() * 1000)}",
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "source": source_skill,
            "type": insight_type,
            "content": content
        }
        
        with open(self.file_path, 'r+') as f:
            data = json.load(f)
            data["insights"].append(new_insight)
            f.seek(0)
            json.dump(data, f, indent=2)
            
        print(f"[{source_skill}] Saved insight: {insight_type}")

    def list_insights(self) -> List[Dict]:
        with open(self.file_path, 'r') as f:
            return json.load(f).get("insights", [])
