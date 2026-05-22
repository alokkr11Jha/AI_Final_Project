from common.base_module import BaseModule
from langchain_core.prompts import ChatPromptTemplate
from common import prompts
from models.response.router_response import RouterResponse

class RouterAgent(BaseModule):
    """
        Routes user query to appropriate agent based on query intent.
        
    Args:
        query: user input query
        
    Returns:
        Route name as string
    """
    
    def __init__(self,llm):
      super().__init__(llm)
      self.llm=llm
      
    def execute(self,query:str):
        
        self.logger.info(f"Routing query: {query}")
        """
         Determine which route/agent should handle the query.

        Args:
            query (str): user input query
            
        Returns:
            Route name as string
        """
        
                
        llm_with_structured_output= self.llm.with_structured_output(RouterResponse)
        
        system_prompt=prompts.ROUTER_SYSTEM_PROMPT
        
        final_prompts= ChatPromptTemplate.from_messages([
            ('system',system_prompt),
            ('human','{query}')
        ])
        
        router = final_prompts | llm_with_structured_output
        route_name=router.invoke({
            'query':query
        })
        
        self.logger.info(f"selected routes: {route_name.route}")
        return route_name.route
      