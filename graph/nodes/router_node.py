from agents.router_agent import RouterAgent

class RouterNode:
    
    def __init__(self,router_agent:RouterAgent):
        self.router_agent=router_agent
    
    def execute(self,state):
        query=state["query"]
        response=self.router_agent.execute(query) 
        
        return {
            "route":response
        } 