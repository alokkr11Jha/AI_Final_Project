from common.base_module import BaseModule
from common.prompts import SYSTEM_PROMPT_FOR_MEMORY_EXTRACTOR
from langchain_core.prompts import ChatPromptTemplate
from models.response.memory_extracted_response import MemoryExtractedResponse
from langchain_groq import ChatGroq
from typing import cast

class MemoryExtractor(BaseModule):
    
    def __init__(self,llm:ChatGroq):
        super().__init__(llm)
        self.llm:ChatGroq=llm
        
        
    def extract_memory(self, query:str, response):
        
        self.logger.info("Executing Extract Memory Method")
        system_prompt= SYSTEM_PROMPT_FOR_MEMORY_EXTRACTOR
        
        final_prompts= ChatPromptTemplate.from_messages([
            ("system",system_prompt),
            ("human","""
             
             User Query:
             {query}
             
             Assistant Response:
             {response}
             """)
        ])
        
        llm_with_structured_output= self.llm.with_structured_output(MemoryExtractedResponse)
        
        chain = final_prompts | llm_with_structured_output
        
        try:
            result = cast(MemoryExtractedResponse,chain.invoke({
                "query":query,
                "response":response
            }))
            self.logger.info(f"Extracted Memory as {result.memory}")

            return result
    
        except Exception as ex:
            self.logger.error(f"Memory extraction failed: {str(ex)}",
                              exc_info= True)
            
            return MemoryExtractedResponse(memory=None, category=None, importance=0)
    