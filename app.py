from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os
from dotenv import load_dotenv
from groq import Groq
import json

load_dotenv()

app = FastAPI(title="Autonomic Enterprise", description="100 AI Agents Orchestrating Enterprise", version="1.0.0")

# Add CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Groq client
groq_api_key = os.getenv("GROQ_API_KEY")
if not groq_api_key:
    raise ValueError("GROQ_API_KEY not found in environment variables.")
groq_client = Groq(api_key=groq_api_key)

# Global agent cache
agent_cache = {}
AGENT_COUNT = 100
MODEL = "llama-3.3-70b-versatile"
  # UPDATED MODEL

class Agent:
    """AI Agent powered by Groq"""
    def __init__(self, agent_id: int, agent_type: str):
        self.agent_id = agent_id
        self.agent_type = agent_type

    async def execute(self, prompt: str):
        """Execute agent prompt using Groq API"""
        try:
            # Add context based on agent type
            system_message = f"You are Agent {self.agent_id} ({self.agent_type}). Be concise and practical."
            message = groq_client.chat.completions.create(
                model=MODEL,
                max_tokens=300,
                temperature=0.7,
                messages=[
                    {"role": "system", "content": system_message},
                    {"role": "user", "content": prompt}
                ]
            )
            result = message.choices[0].message.content
            return result
        except Exception as e:
            error_msg = str(e)
            return f"Error: {error_msg}"

def get_or_create_agent(agent_id: int):
    """Create agent on-demand"""
    if agent_id not in agent_cache:
        if agent_id <= 30:
            agent_type = "sales"
        elif agent_id <= 60:
            agent_type = "ops"
        else:
            agent_type = "compliance"
        agent_cache[agent_id] = Agent(agent_id, agent_type)
    return agent_cache[agent_id]

# ENDPOINTS
@app.get("/")
async def home():
    return {"name": "Autonomic Enterprise", "agents_total": AGENT_COUNT, "agents_active": len(agent_cache), "status": "ready", "model": MODEL, "version": "1.0.0"}

@app.get("/health")
async def health():
    return {"status": "healthy", "agents_cached": len(agent_cache), "max_agents": AGENT_COUNT, "model": MODEL, "api_key_loaded": bool(groq_api_key)}

@app.post("/execute/sales/research")
async def research_lead(company: str):
    # Agent 1: Research a company
    agent = get_or_create_agent(1)
    prompt = f"Research {company}. Give 3 key facts about this company for a sales pitch."
    result = await agent.execute(prompt)
    return {"agent_id": 1, "agent_type": "sales", "task": "research", "company": company, "result": result}

# Add other endpoints as needed...

if __name__ == "__main__":
    import os
    port = int(os.environ.get("PORT", 8000))
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=port, log_level="info")

