import sys
import os
import unittest
import shutil

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../../')))

from core.agent import ProspectorAgent

class TestGlobalSkillResolution(unittest.TestCase):
    
    def test_load_real_superpowers_skill(self):
        """
        Verifies that the agent can load the real 'superpowers' skill from 
        ~/.gemini/antigravity/skills/
        """
        agent = ProspectorAgent()
        
        # 1. Equip Global Skill
        try:
            agent.equip_skill("superpowers")
        except FileNotFoundError:
            self.fail("Agent failed to load 'superpowers'. Check global directory.")

        # 2. Check Manifest
        self.assertEqual(agent.active_skill["name"], "superpowers")
        self.assertIn("antigravity/skills", agent.active_skill["_path"]) # Verify it came from global
        
    def test_local_precedence(self):
        """
        Verifies that if a skill exists in BOTH local and global, 
        the LOCAL one is loaded (Shadowing).
        """
        # Create a temp local skill that shadows the global one
        os.makedirs("skills/mock_global_skill", exist_ok=True)
        with open("skills/mock_global_skill/SKILL.yaml", "w") as f:
            f.write("name: mock_global_skill\ndescription: LOCAL SHADOW")
            
        try:
            agent = ProspectorAgent()
            agent.equip_skill("mock_global_skill")
            
            # Should be the local one
            self.assertEqual(agent.active_skill["description"], "LOCAL SHADOW")
            self.assertNotIn("global_skills", agent.active_skill["_path"])
            
        finally:
            # Cleanup
            shutil.rmtree("skills/mock_global_skill")

if __name__ == "__main__":
    unittest.main()
