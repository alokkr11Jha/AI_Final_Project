from langchain_classic.embeddings import HuggingFaceEmbeddings
from config.settings import Settings
from typing import List
from common.base_module import BaseModule

class Embedder(BaseModule):
    
    def __init__(self,llm):
        if not Settings.EMBEDDING_MODEL:
            raise ValueError('EMBEDDING_MODEL not configured')
        super().__init__(llm)
    
    def docs_embedding(self,docs: List[str])->List[list[float]]:
        return self.llm.embed_documents(docs)
    
    def query_embedding(self,query:str)-> List[float]:
        return self.llm.embed_query(query)
    
    def get_embedding_model(self):
        return self.llm