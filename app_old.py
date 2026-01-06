from fastapi import FastAPI
from contextlib import asynccontextmanager
import os

class AgentManager:
    def __init__(self):
        self.agents = {}
        self.initialized = False
    
    async def init(self):
        if not self.initialized:
            self.agents = {i: f"Agent_{i}" for i in range(100)}
            self.initialized = True

manager = AgentManager()

@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        await manager.init()
        print("✅ Agents initialized")
    except Exception as e:
        print(f"Init error: {e}")
    yield
    print("Shutting down...")

app = FastAPI(
    title="Autonomic Enterprise",
    description="Supply Chain AI",
    version="1.0.0",
    lifespan=lifespan
)

@app.get("/healthz")
async def healthz():
    return {"status":"healthy","agents":len(manager.agents),"ready":True}

@app.get("/research")
async def research(query: str = "Tesla supply chain"):
    return {"query": query, "agents_used": len(manager.agents), "status": "processing"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.getenv("PORT", 8000)))
