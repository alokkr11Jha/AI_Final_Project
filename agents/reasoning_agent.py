from common.prompts import REASONING_SYSTEM_PROMPT,PLATFORM_CONTEXT
from langchain_core.prompts import ChatPromptTemplate
from common.base_module import BaseModule
from langchain_core.messages import SystemMessage,HumanMessage,BaseMessage
from langchain_groq import ChatGroq
from services.resilience.circuit_breaker import CircuitBreaker
from config.settings import Settings

class ReasoningAgent(BaseModule):
    
    def __init__(self,llm:ChatGroq,circuit_breaker:CircuitBreaker):
        super().__init__(llm)
        self.circuit_breaker=circuit_breaker

    async def execute(self, query: str,tool_response="",context="",long_term_memory_context="",short_term_memory_context=""):
        
        self.logger.info("Excetuting Reasoning Agent")
        
        messages:list[BaseMessage]=[SystemMessage(content=REASONING_SYSTEM_PROMPT)]
        
        if short_term_memory_context:
            messages.append(SystemMessage(content=f"Conversation History:\n{short_term_memory_context}"))
        
        if long_term_memory_context:
            messages.append(SystemMessage(content=f"Long Term Memory:\n{long_term_memory_context}"))
            
        if context:
            messages.append(SystemMessage(content=f"Retrieved Context:\n{context}"))
        
        if tool_response:
            messages.append(SystemMessage(content=f"Tool Response:\n{tool_response}"))
        
        
        messages.append(SystemMessage(content=f"Platform Context:\n{PLATFORM_CONTEXT}"))
        
        messages.append(HumanMessage(content=query))
      
        async for chunk in self.circuit_breaker.execute_stream(self.llm.astream,(Exception,),int(Settings.MAX_RETRIES),int(Settings.DELAY),messages):
            if chunk.content:
                yield chunk.content