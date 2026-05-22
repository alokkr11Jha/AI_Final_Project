from common.base_module import BaseModule
from models.response.tool_name_response import ToolNameResponse
from langchain_core.prompts import ChatPromptTemplate
from common.prompts import TOOLS_SYSTEM_PROMPT
from langchain_community.utilities import ArxivAPIWrapper,WikipediaAPIWrapper
from langchain_community.tools import ArxivQueryRun,WikipediaQueryRun
from langchain_community.tools import DuckDuckGoSearchResults
from tavily import TavilyClient

class ToolsAgent(BaseModule):
    
    def __init__(self, llm):
        super().__init__(llm)
        self.llm=llm
  
    def execute(self, query:str):
        self.logger.info("Executing Tool Agent")
        llm_with_structured_output= self.llm.with_structured_output(ToolNameResponse)
        system_prompt= TOOLS_SYSTEM_PROMPT
        
        final_prompt=ChatPromptTemplate.from_messages([
            ('system',system_prompt),
            ('human','{query}')
        ])
        
        tool_router = final_prompt | llm_with_structured_output
        
        tool_response = tool_router.invoke({
            'query':query
        })
        
        tool_name_to_route= tool_response.tool_name
        
        self.logger.info(f"Selected Tool: {tool_name_to_route}")
        
        if 'wikipedia_search'==tool_name_to_route:
           response= self.wikipedia_search(query)
           return {
               "tool_response":response,
               "tool_used":tool_name_to_route
           }
            
        elif 'arxiv_search'==tool_name_to_route:
            response = self.arxiv_search(query)
            return {
               "tool_response":response,
               "tool_used":tool_name_to_route
           }            
        elif 'internet_search'==tool_name_to_route:
            response= self.internet_search(query)
            return {
               "tool_response":response,
               "tool_used":tool_name_to_route
           }
        else:
            return {
                "tool_response":"",
                "tool_used":"none"
            }    
    
    
    def wikipedia_search(self,query:str):
        api_wrapper=WikipediaAPIWrapper(top_k_results=1,doc_content_chars_max=15000) # type: ignore
        wiki_run=WikipediaQueryRun(api_wrapper=api_wrapper)
        return wiki_run.invoke(query)
        


    def arxiv_search(self,query:str):
            arxiv_wrapper=ArxivAPIWrapper(top_k_results=1, doc_content_chars_max=15000) # type: ignore
            arxiv_run=ArxivQueryRun(api_wrapper=arxiv_wrapper)
            return arxiv_run.invoke(query)
    
    def internet_search(self,query:str):
       self.logger.info("Executing Internet Search")
       search= TavilyClient()
       return search.search(query)
     
