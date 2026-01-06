import asyncio
import json
from typing import Any, Dict, List
from groq import Groq
import os
from datetime import datetime

class BaseAgent:
    """Foundation for all 1000 agents"""
    
    def __init__(self, agent_id: int, agent_type: str, function: str):
        self.id = agent_id
        self.type = agent_type
        self.function = function
        self.status = "active"
        self.created_at = datetime.now()
        self.groq_client = Groq(api_key=os.getenv("GROQ_API_KEY"))
        self.call_count = 0
        self.last_execution = None
        self.error_count = 0
    
    async def execute(self, prompt: str, context: Dict = None) -> str:
        """Execute agent task with Groq AI"""
        try:
            self.call_count += 1
            response = self.groq_client.chat.completions.create(
                model="llama-3.1-70b-versatile",
                messages=[
                    {"role": "user", "content": self._build_prompt(prompt, context)}
                ],
                max_tokens=500,
                temperature=0.3
            )
            self.last_execution = datetime.now()
            return response.choices.message.content
        except Exception as e:
            self.error_count += 1
            return f"Error: {str(e)}"
    
    def _build_prompt(self, prompt: str, context: Dict = None) -> str:
        """Build context-aware prompt"""
        if context:
            context_str = json.dumps(context)
            return f"Context: {context_str}\n\nTask: {prompt}"
        return prompt
    
    def get_status(self) -> Dict:
        """Return agent status"""
        return {
            "id": self.id,
            "type": self.type,
            "function": self.function,
            "status": self.status,
            "calls": self.call_count,
            "errors": self.error_count,
            "last_execution": self.last_execution
        }

class SalesAgent(BaseAgent):
    """Sales-specific agents (1-250)"""
    
    async def research_company(self, company_name: str) -> str:
        prompt = f"Research {company_name}: industry, size, budget, pain points. Be specific."
        return await self.execute(prompt)
    
    async def generate_outreach(self, company: str, contact: str) -> str:
        prompt = f"Write personalized cold email to {contact} at {company}. Max 100 words."
        return await self.execute(prompt, {"type": "outreach"})
    
    async def qualify_lead(self, lead_data: Dict) -> str:
        prompt = f"Qualify lead: {json.dumps(lead_data)}. Score 1-10 + next step."
        return await self.execute(prompt)

class OpsAgent(BaseAgent):
    """Operations agents (251-500)"""
    
    async def sync_crm_erp(self, crm_data: Dict) -> Dict:
        prompt = f"Transform CRM to ERP format: {json.dumps(crm_data)}"
        result = await self.execute(prompt)
        return {"status": "synced", "data": result}
    
    async def detect_error(self, error_log: str) -> str:
        prompt = f"Analyze error and suggest fix: {error_log}"
        return await self.execute(prompt)
    
    async def monitor_workflow(self, workflow_state: Dict) -> str:
        prompt = f"Monitor workflow: {json.dumps(workflow_state)}. Alert if issues."
        return await self.execute(prompt)

class ComplianceAgent(BaseAgent):
    """Compliance agents (501-750)"""
    
    async def check_policy(self, action: str) -> Dict:
        prompt = f"Is this compliant with SOC2/GDPR? Action: {action}. Reply: yes/no + reason."
        result = await self.execute(prompt)
        return {"compliant": "yes" in result.lower(), "reason": result}
    
    async def generate_audit_log(self, event: Dict) -> str:
        prompt = f"Generate audit log for: {json.dumps(event)}. Include timestamp, user, action."
        return await self.execute(prompt)
    
    async def risk_assessment(self, data: Dict) -> str:
        prompt = f"Risk assessment: {json.dumps(data)}. Rate: low/medium/high + mitigation."
        return await self.execute(prompt)

class FinanceAgent(BaseAgent):
    """Finance agents (751-900)"""
    
    async def match_invoices(self, invoice_data: Dict) -> str:
        prompt = f"Match invoices to POs: {json.dumps(invoice_data)}. Find discrepancies."
        return await self.execute(prompt)
    
    async def forecast_cashflow(self, historical_data: Dict) -> str:
        prompt = f"Forecast 3 months cashflow: {json.dumps(historical_data)}. Trend analysis."
        return await self.execute(prompt)

class HRAgent(BaseAgent):
    """HR agents (901-1000)"""
    
    async def process_onboarding(self, employee_data: Dict) -> str:
        prompt = f"Onboarding checklist for: {json.dumps(employee_data)}. Tech, compliance, training."
        return await self.execute(prompt)
    
    async def benefits_enrollment(self, employee_id: str) -> str:
        prompt = f"Benefits recommendations for employee {employee_id}. Personalized options."
        return await self.execute(prompt)

