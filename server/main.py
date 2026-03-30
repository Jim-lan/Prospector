import sys
import os
import uvicorn
import logging
from fastapi import FastAPI, HTTPException, BackgroundTasks
from fastapi.middleware.cors import CORSMiddleware
from typing import Dict, Any, List, Optional
from pydantic import BaseModel

# Add project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '../')))

from core.agent import ProspectorAgent
from core.knowledge_engine import KnowledgeEngine
from skills.cartographer.scripts.explorer import propose_implicit_relationships

# Setup Logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("ProspectorServer")

app = FastAPI(title="Gemlan Tech - Prospector API", version="0.1.0")

# CORS (Allow Next.js frontend)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Core Components
knowledge_engine = KnowledgeEngine()
# Initialize the agent with the repository root so skills load from the project tree.
agent = ProspectorAgent(base_path=os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

class ScanRequest(BaseModel):
    skill_name: str
    target: str

class ExecuteRequest(BaseModel):
    user_text: str
    policy_id: Optional[str] = None

class LegacyPolicyRequest(BaseModel):
    policy_id: str

@app.get("/health")
def health_check():
    return {"status": "ok", "system": "Gemlan Tech Mining Engine"}

@app.get("/api/skills")
def list_skills():
    """Returns list of available skills (Mocked for now based on known skills)."""
    # In a real impl, we'd list the skills/ directory.
    return {
        "skills": [
            {"id": "lantern", "name": "The Lantern", "desc": "Metadata Discovery"},
            {"id": "pickaxe", "name": "The Pickaxe", "desc": "Precision Extraction"},
            {"id": "sifter", "name": "The Sifter", "desc": "Log Analysis"},
            {"id": "cartographer", "name": "The Cartographer", "desc": "Relationship Discovery"},
            {"id": "assayer", "name": "The Assayer", "desc": "Forecasting"},
            {"id": "policy_fetcher", "name": "Policy Fetcher", "desc": "Legacy Policy Lookup"}
        ]
    }

@app.get("/api/knowledge/graph")
def get_knowledge_graph(resource_id: str = None):
    """
    Returns the Knowledge Graph for visualization.
    If resource_id is provided, returns findings for that resource.
    """
    # For MVP, we'll return a mock graph structure or real findings if available.
    # Currently KnowledgeEngine stores 'findings'. We need to convert them to Nodes/Edges for React Flow.
    
    # 1. Get all resources if no specific one
    # Note: KnowledgeEngine needs a method to list resources. We'll add that or query DB directly.
    # For this phase, let's just query the DB directly here for simplicity or assume a demo resource.
    
    import duckdb
    conn = duckdb.connect("knowledge.db")
    try:
        # Fetch Resources (Nodes)
        resources = conn.execute("SELECT resource_id, fingerprint FROM resources").fetchall()
        
        # Fetch Findings (Edges/Insights)
        findings = conn.execute("SELECT resource_id, content, finding_type FROM findings").fetchall()
        
        nodes = []
        edges = []
        
        # Add Resource Nodes
        for res in resources:
            r_id = res[0]
            nodes.append({
                "id": r_id,
                "type": "resource",
                "data": {"label": os.path.basename(r_id), "details": r_id},
                "position": {"x": 100, "y": 100} # Layout algo needed later
            })
            
        # Add Finding Nodes/Edges
        for idx, f in enumerate(findings):
             source_id = f[0]
             # Content is JSON string
             import json
             content = json.loads(f[1])
             f_type = f[2]
             
             if f_type == "RELATIONSHIP":
                 # Create Edge between Tables?
                 # content = {candidate: {parent_table, child_table...}}
                 # Since we don't have unique IDs for tables in resources yet, 
                 # we'll just show the relationship as a child node of the resource for now.
                 
                 rel_id = f"rel_{idx}"
                 nodes.append({
                     "id": rel_id, 
                     "type": "finding", 
                     "data": {
                         "label": f"{content['candidate']['parent_table']} -> {content['candidate']['child_table']}", 
                         "score": content['verification']['score']
                     },
                     "position": {"x": 300, "y": 100 + (idx * 50)} 
                 })
                 edges.append({
                     "id": f"e_{idx}",
                     "source": source_id,
                     "target": rel_id,
                     "animated": True
                 })
                 
        return {"nodes": nodes, "edges": edges}
        
    except Exception as e:
        logger.error(f"Graph Error: {e}")
        return {"nodes": [], "edges": [], "error": str(e)}
    finally:
        conn.close()

def run_background_scan(skill_name: str, target: str):
    logger.info(f"Running background scan: {skill_name} on {target}")
    if skill_name == "cartographer":
        # Run Cartographer
        propose_implicit_relationships(target)
    # Add other skills here
    logger.info("Scan complete.")

@app.post("/api/agent/scan")
async def trigger_scan(request: ScanRequest, background_tasks: BackgroundTasks):
    """Triggers a skill against a target."""
    # Validate target existence
    if not os.path.exists(request.target):
        raise HTTPException(status_code=404, detail="Target not found")
        
    # Run in background to avoid blocking API
    background_tasks.add_task(run_background_scan, request.skill_name, request.target)
    
    return {"status": "started", "message": f"Prospector started mining {request.target} with {request.skill_name}"}

@app.post("/api/agent/execute")
def execute_user_request(request: ExecuteRequest):
    """Parses a user request, selects the correct skill, and returns the final response."""
    try:
        response = agent.execute_request(request.user_text, policy_id=request.policy_id)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc))
    except Exception as exc:
        logger.error(f"Agent execution failed: {exc}")
        raise HTTPException(status_code=500, detail="Agent execution failed.")

    if response.get("policy_id"):
        knowledge_engine.add_finding(
            resource_id=f"policy:{response['policy_id']}",
            finding_type="POLICY_DETAIL",
            content=response["result"],
            confidence=1.0,
        )

    return {"status": "ok", "data": response}

@app.post("/api/legacy/policy")
def get_policy_details(request: LegacyPolicyRequest):
    """Direct legacy policy lookup, bypassing natural-language routing."""
    try:
        response = agent.execute_request("policy lookup", policy_id=request.policy_id)
    except ValueError as exc:
        raise HTTPException(status_code=404, detail=str(exc))
    except Exception as exc:
        logger.error(f"Policy lookup failed: {exc}")
        raise HTTPException(status_code=500, detail="Legacy policy lookup failed.")

    knowledge_engine.add_finding(
        resource_id=f"policy:{request.policy_id}",
        finding_type="POLICY_DETAIL",
        content=response["result"],
        confidence=1.0,
    )

    return {"status": "ok", "data": response}

if __name__ == "__main__":
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
