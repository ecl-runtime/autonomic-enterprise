from fastapi import FastAPI, HTTPException
import asyncio
import os
from dotenv import load_dotenv

load_dotenv()

app = FastAPI(
    title="Autonomic Enterprise",
    description="100 AI Agents Orchestrating Enterprise",
    version="1.0.0"
)

# Global agent cache (initialize only when needed)
agent_cache = {}
AGENT_COUNT = 100

def get_or_create_agent(agent_id: int):
    """Create agent on-demand (not all upfront)"""
    if agent_id not in agent_cache:
        from agents.base_agent import SalesAgent, OpsAgent, ComplianceAgent
        
        if agent_id <= 30:
            agent_cache[agent_id] = SalesAgent(agent_id, "sales", "lead_research")
        elif agent_id <= 60:
            agent_cache[agent_id] = OpsAgent(agent_id, "ops", "data_sync")
        else:
            agent_cache[agent_id] = ComplianceAgent(agent_id, "compliance", "policy_check")
    
    return agent_cache[agent_id]

@app.get("/")
async def home():
    return {
        "name": "Autonomic Enterprise",
        "agents": AGENT_COUNT,
        "status": "ready"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy",
        "agents_cached": len(agent_cache),
        "max_agents": AGENT_COUNT
    }

@app.get("/agents/status")
async def agents_status():
    return {
        "total_agents": AGENT_COUNT,
        "active_agents": len(agent_cache),
        "memory_efficient": True
    }

@app.post("/execute/sales/research")
async def research_lead(company: str):
    agent = get_or_create_agent(1)
    result = await agent.research_company(company)
    return {"agent_id": 1, "result": result}

@app.post("/execute/ops/sync")
async def sync_data(source: str, destination: str, data: dict):
    agent = get_or_create_agent(31)
    result = await agent.sync_crm_erp(data)
    return {"agent_id": 31, "result": result}

@app.post("/execute/compliance/policy")
async def check_policy(action: str):
    agent = get_or_create_agent(61)
    result = await agent.check_policy(action)
    return {"agent_id": 61, "result": result}

@app.post("/execute/any")
async def execute_agent(agent_id: int, prompt: str):
    if agent_id < 1 or agent_id > AGENT_COUNT:
        return {"error": f"Agent {agent_id} not found (1-{AGENT_COUNT})"}
    agent = get_or_create_agent(agent_id)
    result = await agent.execute(prompt)
    return {"agent_id": agent_id, "result": result}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000, reload=False)

