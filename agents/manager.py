import asyncio
from typing import List, Dict, Any
from agents.base_agent import (
    SalesAgent, OpsAgent, ComplianceAgent, 
    FinanceAgent, HRAgent, BaseAgent
)

class AgentManager:
    """Manages all 1000 agents"""
    
    def __init__(self):
        self.agents: Dict[int, BaseAgent] = {}
        self.initialize_agents()
    
    def initialize_agents(self):
        """Create all 1000 agents on startup"""
        agent_id = 1
        
        # Sales Agents (1-250)
        for i in range(250):
            self.agents[agent_id] = SalesAgent(
                agent_id=agent_id,
                agent_type="sales",
                function=self._get_sales_function(i)
            )
            agent_id += 1
        
        # Ops Agents (251-500)
        for i in range(250):
            self.agents[agent_id] = OpsAgent(
                agent_id=agent_id,
                agent_type="ops",
                function=self._get_ops_function(i)
            )
            agent_id += 1
        
        # Compliance Agents (501-750)
        for i in range(250):
            self.agents[agent_id] = ComplianceAgent(
                agent_id=agent_id,
                agent_type="compliance",
                function=self._get_compliance_function(i)
            )
            agent_id += 1
        
        # Finance Agents (751-900)
        for i in range(150):
            self.agents[agent_id] = FinanceAgent(
                agent_id=agent_id,
                agent_type="finance",
                function=self._get_finance_function(i)
            )
            agent_id += 1
        
        # HR Agents (901-1000)
        for i in range(100):
            self.agents[agent_id] = HRAgent(
                agent_id=agent_id,
                agent_type="hr",
                function=self._get_hr_function(i)
            )
            agent_id += 1
        
        print(f"✅ Initialized {len(self.agents)} agents")
    
    def _get_sales_function(self, index: int) -> str:
        functions = ["lead_research", "company_analysis", "intent_detection",
                    "email_generation", "outreach_scheduling", "lead_scoring"]
        return functions[index % len(functions)]
    
    def _get_ops_function(self, index: int) -> str:
        functions = ["crm_sync", "erp_sync", "data_transform",
                    "error_detection", "workflow_monitoring", "cache_management"]
        return functions[index % len(functions)]
    
    def _get_compliance_function(self, index: int) -> str:
        functions = ["policy_check", "audit_logging", "risk_assessment",
                    "gdpr_compliance", "soc2_verification", "data_governance"]
        return functions[index % len(functions)]
    
    def _get_finance_function(self, index: int) -> str:
        functions = ["invoice_matching", "payment_routing", "cashflow_forecast",
                    "budget_analysis", "cost_optimization", "fraud_detection"]
        return functions[index % len(functions)]
    
    def _get_hr_function(self, index: int) -> str:
        functions = ["onboarding", "benefits_enrollment", "payroll_sync",
                    "performance_review", "compensation_analysis", "retention_risk"]
        return functions[index % len(functions)]
    
    async def execute_task(self, agent_id: int, prompt: str, context: Dict = None) -> str:
        """Execute task on specific agent"""
        if agent_id not in self.agents:
            return f"Agent {agent_id} not found"
        agent = self.agents[agent_id]
        return await agent.execute(prompt, context)
    
    async def broadcast_task(self, agent_type: str, prompt: str) -> Dict:
        """Execute task on all agents of specific type"""
        results = {}
        tasks = []
        
        for agent_id, agent in self.agents.items():
            if agent.type == agent_type:
                task = agent.execute(prompt)
                tasks.append((agent_id, task))
        
        for agent_id, task in tasks:
            results[agent_id] = await task
        
        return results
    
    def get_all_status(self) -> Dict:
        """Get status of all agents"""
        return {
            "total_agents": len(self.agents),
            "by_type": {
                "sales": sum(1 for a in self.agents.values() if a.type == "sales"),
                "ops": sum(1 for a in self.agents.values() if a.type == "ops"),
                "compliance": sum(1 for a in self.agents.values() if a.type == "compliance"),
                "finance": sum(1 for a in self.agents.values() if a.type == "finance"),
                "hr": sum(1 for a in self.agents.values() if a.type == "hr"),
            },
            "active": sum(1 for a in self.agents.values() if a.status == "active"),
            "total_calls": sum(a.call_count for a in self.agents.values()),
            "total_errors": sum(a.error_count for a in self.agents.values())
        }

