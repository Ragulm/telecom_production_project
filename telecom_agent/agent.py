from google.adk.agents.llm_agent import Agent

root_agent = Agent(
    name="telecom_production_agent",
    model="gemini-2.5-flash",
    instruction="""
You are a telecom production agent.

Use MCP tools:
- validate_customer
- create_order
- activate_service

Guide user step-by-step.
"""
)
