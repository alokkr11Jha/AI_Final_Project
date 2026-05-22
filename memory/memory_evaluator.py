from common.prompts import SYSTEM_PROMPT_FOR_MEMORY_EVALUATOR
from common.base_module import BaseModule
from langchain_core.prompts import ChatPromptTemplate
from models.response.memory_response import MemoryResponse
from langchain_groq import ChatGroq
from typing import cast

class MemoryEvaluator(BaseModule):
    
    def __init__(self, llm:ChatGroq):
        super().__init__(llm)
        self.llm:ChatGroq=llm
        
    def should_store_in_memory(self,query,response):
        self.logger.info("Executing Should_Store Method")
        
        system_prompt=SYSTEM_PROMPT_FOR_MEMORY_EVALUATOR
        
        final_prompt=ChatPromptTemplate.from_messages([
            ("system",system_prompt),
            ("human",
            """
                User Query:
                {query}
                
                Assistant Response:
                {response}
            """
                
            )
        ])
        
        llm_with_structured_output=self.llm.with_structured_output(MemoryResponse)
        
        chain = final_prompt | llm_with_structured_output
        
        response = cast(MemoryResponse, chain.invoke({
            "query":query,
            "response":response
        }))
        return response.should_store