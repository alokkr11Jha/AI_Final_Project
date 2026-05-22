from agents.reasoning_agent import ReasoningAgent
from common.base_module import BaseModule
from graph.graph_state import GraphState
from services.middleware.summarize_context import SummarizeContext
from config.settings import Settings

class ReasoningNode(BaseModule):

    def __init__(self,reasoning_agent:ReasoningAgent,llm):
        super().__init__(llm)
        self.reasoning_agent=reasoning_agent
        self.summarized_context=SummarizeContext(self.llm)
        
    async def execute(self,state:GraphState):
       query=state.get("query")
       tool_response=state.get('tool_response')
       context=state.get('context')
       long_term_memory_context=state.get('long_term_memory_context')
       short_term_memory_context=state.get('short_term_memory_context')
       
       if not query:
           raise ValueError("Query Not Found")
       
       tool_summarized_response=self.summarized_context.summarize_system_context(tool_response,Settings.TOOL_RESPONSE_MAX_TOKENS)
       short_term_memory_summarized_context=self.summarized_context.summarize_system_context(short_term_memory_context,Settings.SHORT_MEMORY_MAX_TOKENS)
       long_term_memory_summarized_context=self.summarized_context.summarize_system_context(long_term_memory_context,Settings.LONG_MEMORY_MAX_TOKENS)
       summarized_context=self.summarized_context.summarize_system_context(context,Settings.TOOL_RESPONSE_MAX_TOKENS)
       
       response_stream= self.reasoning_agent.execute(query=query,
                                                     tool_response=tool_summarized_response,
                                                     context=summarized_context,
                                                     short_term_memory_context=short_term_memory_summarized_context,
                                                     long_term_memory_context=long_term_memory_summarized_context)
       
       return {
           "response":response_stream
           }