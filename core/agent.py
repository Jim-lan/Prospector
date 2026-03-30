import os
import re
import yaml
import importlib.util
import logging
from typing import Dict, Any, Callable, Optional

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("ProspectorCore")

class SkillLoader:
    def __init__(self, skills_dir: str = "skills"):
        self.local_skills_dir = skills_dir
        self.global_skills_dir = os.path.expanduser("~/.gemini/antigravity/skills")

    def _resolve_skill_path(self, skill_name: str) -> str:
        """Resolves the skill directory, prioritizing Local -> Global."""
        # 1. Check Local
        local_path = os.path.join(self.local_skills_dir, skill_name)
        if os.path.isdir(local_path):
            return local_path
        
        # 2. Check Global
        global_path = os.path.join(self.global_skills_dir, skill_name)
        if os.path.isdir(global_path):
            logger.info(f"Skill '{skill_name}' not found locally. Loading from Global Registry: {global_path}")
            return global_path

        raise FileNotFoundError(f"Skill '{skill_name}' not found in Local ({local_path}) or Global ({global_path})")

    def load_skill_manifest(self, skill_name: str) -> Dict[str, Any]:
        """Loads the SKILL.md or SKILL.yaml manifest."""
        skill_path = self._resolve_skill_path(skill_name)
        
        # Check for YAML
        yaml_path = os.path.join(skill_path, "SKILL.yaml")
        if os.path.exists(yaml_path):
            with open(yaml_path, 'r') as f:
                data = yaml.safe_load(f)
                data["_path"] = skill_path
                return data

        # Check for Markdown (SKILL.md)
        md_path = os.path.join(skill_path, "SKILL.md")
        if os.path.exists(md_path):
             # For now, just return basic metadata if SKILL.md exists
             # Future: Parse frontmatter if needed
             return {"name": skill_name, "description": "Loaded from SKILL.md", "_path": skill_path}

        # Fallback (Directory exists but no manifest)
        return {"name": skill_name, "description": "Loaded generic skill", "_path": skill_path}

    def load_skill_tools(self, skill_name: str) -> Dict[str, Callable]:
        """Dynamically loads python scripts from the resolved skills scripts directory."""
        tools = {}
        try:
            skill_path = self._resolve_skill_path(skill_name)
            scripts_dir = os.path.join(skill_path, "scripts")
        except FileNotFoundError:
            return tools

        if not os.path.exists(scripts_dir):
            return tools

        for filename in os.listdir(scripts_dir):
            if filename.endswith(".py") and not filename.startswith("__"):
                module_name = filename[:-3]
                file_path = os.path.join(scripts_dir, filename)
                spec = importlib.util.spec_from_file_location(module_name, file_path)
                if spec and spec.loader:
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)
                    # Register public functions as tools
                    for attr_name in dir(module):
                        attr = getattr(module, attr_name)
                        if callable(attr) and not attr_name.startswith("_"):
                            tools[attr_name] = attr
        return tools

class ProspectorAgent:
    def __init__(self, base_path: str = "."):
        self.base_path = base_path
        self.loader = SkillLoader(os.path.join(base_path, "skills"))
        self.active_skill = None
        self.tools = {}

    def equip_skill(self, skill_name: str):
        logger.info(f"Equipping skill: {skill_name}...")
        try:
            self.active_skill = self.loader.load_skill_manifest(skill_name)
            self.tools = self.loader.load_skill_tools(skill_name)
            logger.info(f"Successfully equipped {skill_name}. Tools available: {list(self.tools.keys())}")
        except Exception as e:
            logger.error(f"Failed to equip skill {skill_name}: {e}")
            raise

    def use_tool(self, tool_name: str, **kwargs):
        if tool_name not in self.tools:
            raise ValueError(f"Tool {tool_name} is not available in the current skill.")
        logger.info(f"Using tool: {tool_name} with args: {kwargs}")
        return self.tools[tool_name](**kwargs)

    def select_skill_for_request(self, user_text: str) -> Optional[str]:
        normalized = user_text.lower().strip()
        if "policy" in normalized:
            return "policy_fetcher"
        return None

    def extract_policy_id(self, user_text: str) -> str:
        normalized = user_text.lower()
        patterns = [
            r"\bpolicy[-\s]*id[:\s]*(\w+)\b",
            r"\bpol(?:icy)?[-\s]*(\w+)\b",
            r"\b(\d{4,})\b",
        ]

        for pattern in patterns:
            match = re.search(pattern, normalized)
            if match:
                return match.group(1).upper()

        raise ValueError("Could not parse a policy ID from the request. Provide a policy ID or use text like 'policy id 123456'.")

    def execute_request(self, user_text: str, policy_id: Optional[str] = None) -> Dict[str, Any]:
        skill_name = self.select_skill_for_request(user_text)
        if not skill_name:
            raise ValueError("Unable to infer the right skill from the request. Try mentioning a legacy policy or policy id.")

        self.equip_skill(skill_name)
        resolved_policy_id = policy_id or self.extract_policy_id(user_text)

        result = self.use_tool("fetch_policy_details", policy_id=resolved_policy_id)
        return {
            "skill": skill_name,
            "policy_id": resolved_policy_id,
            "result": result,
        }
