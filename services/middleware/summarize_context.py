from common.base_module import BaseModule
from transformers import AutoTokenizer
from config.settings import Settings
from langchain_core.messages import HumanMessage
from langchain_core.documents import Document

class SummarizeContext(BaseModule):
    
    def __init__(self, llm):
        super().__init__(llm)
        self.tokenizer=AutoTokenizer.from_pretrained(Settings.TOKENIZER_MODEL)

    
    def summarize_system_context(self, context,max_context_token):
        context=self.normalize_context(context)
        
        if not context:
            return ""
        
        context_token_count= self.count_token(context)
        
        if context_token_count < int(max_context_token):
            return context
        
        self.logger.info(f"Before summarizing context token length : {context_token_count}")
        prompt = f"""
                You are an enterprise AI context compression assistant.
        Your task:
        - compress the context
        - preserve technical meaning
        - preserve APIs
        - preserve architecture details
        - preserve important facts
        - remove redundancy
        - remove noise
        - keep concise
        Context:
        {context}
        """

        response = self.llm.invoke([HumanMessage(content=prompt)])
        self.logger.info(f"After summarizing context token length : {self.count_token(response.content)}")

        return response.content
    
    def count_token(self,context):
        return len(self.tokenizer.encode(context))
    
    def normalize_context(self, context):
        
        if context is None:
            return ""
        
        if isinstance(context,str):
            return context
        
        if isinstance(context,list):
            formatted_context=[]
            
            for item in context:
                
                if isinstance(item, Document):
                 formatted_context.append(item.page_content)
                 
                else:
                    formatted_context.append(str(item))
                    
            return "\n".join(formatted_context)
        
        return str(context)
    
