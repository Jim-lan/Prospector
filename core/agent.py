import os
import yaml
import importlib.util
import logging
from typing import Dict, Any, Callable

# Configure logging
logging.basicConfig(level=logging.INFO, format='%(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger("ProspectorCore")

class SkillLoader:
    def __init__(self, skills_dir: str = "skills"):
        self.skills_dir = skills_dir

    def load_skill_manifest(self, skill_name: str) -> Dict[str, Any]:
        """Loads the SKILL.md or SKILL.yaml manifest."""
        # For simplicity in this phase, we look for SKILL.yaml as strictly structured metadata
        # In a full version, this might parse the markdown frontmatter
        manifest_path = os.path.join(self.skills_dir, skill_name, "SKILL.yaml")
        if not os.path.exists(manifest_path):
             # Fallback to checking if directory exists
             if os.path.isdir(os.path.join(self.skills_dir, skill_name)):
                 return {"name": skill_name, "description": "Loaded generic skill"}
             raise FileNotFoundError(f"Skill {skill_name} not found at {manifest_path}")
        
        with open(manifest_path, 'r') as f:
            return yaml.safe_load(f)

    def load_skill_tools(self, skill_name: str) -> Dict[str, Callable]:
        """Dynamically loads python scripts from the skills scripts directory."""
        tools = {}
        scripts_dir = os.path.join(self.skills_dir, skill_name, "scripts")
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
