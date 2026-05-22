from agents.reasoning_agent import ReasoningAgent
from common.base_module import BaseModule

class FallbackMechanism(BaseModule):
    
    def __init__(self,reasoning_agent:ReasoningAgent):
        self.reasoning_agent=reasoning_agent
        super().__init__()
    
    async def execute_fallback(self,query:str,short_term_memory="",long_term_memory=""):
        self.logger.info("Executing fallback method")
        async for chunk in self.reasoning_agent.execute(query=query,short_term_memory_context=short_term_memory,long_term_memory_context=long_term_memory):
            yield chunk