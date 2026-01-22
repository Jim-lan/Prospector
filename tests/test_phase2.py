import sys
import os
import sqlite3

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from core.agent import ProspectorAgent

def setup_dummy_db():
    """Creates a temporary dummy database for testing."""
    db_name = "test_mine.db"
    if os.path.exists(db_name):
        os.remove(db_name)
    
    conn = sqlite3.connect(db_name)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE gold_veins (
            id INTEGER PRIMARY KEY,
            location TEXT,
            purity REAL
        )
    """)
    cursor.execute("INSERT INTO gold_veins (location, purity) VALUES ('Sector 7', 0.99)")
    conn.commit()
    conn.close()
    return db_name

def test_lantern_skill():
    print("--- Starting Test: Lantern Skill ---")
    
    # 1. Setup Data Source
    db_path = setup_dummy_db()
    print(f"Created dummy DB at {db_path}")

    # 2. Initialize Agent
    agent = ProspectorAgent(base_path=os.getcwd())
    
    # 3. Equip Skill
    try:
        agent.equip_skill("lantern")
    except Exception as e:
        print(f"FAILED to equip skill: {e}")
        return

    # 4. Use Tool
    print("Attempting to use 'discover_sqlite_schema'...")
    try:
        result = agent.use_tool("discover_sqlite_schema", db_path=db_path)
        print("Result from Lantern:")
        print(result)
        
        # Validation
        if "gold_veins" in result.get("tables", {}):
            print("✅ SUCCESS: Found 'gold_veins' table.")
        else:
            print("❌ FAILURE: Did not find expected table.")
            
    except Exception as e:
        print(f"FAILED to execute tool: {e}")
        import traceback
        traceback.print_exc()

    # Cleanup
    if os.path.exists(db_path):
        os.remove(db_path)

if __name__ == "__main__":
    test_lantern_skill()
