from agents.tools_agent import ToolsAgent

class ToolNode:
    
    def __init__(self,tools_agent:ToolsAgent):
        self.tools_agent=tools_agent
    
    def execute(self,state):
        query=state["query"]
        
        response = self.tools_agent.execute(query)
        return response