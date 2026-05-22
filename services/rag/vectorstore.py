from langchain_community.vectorstores import FAISS
from typing import List
from config.settings import Settings

class VectorStore:
   
    def __init__(self,embedding):
        self.embedding=embedding
        self.db=None
   
    def add_documets(self,docs):
        if self.db is None:
            self.db= FAISS.from_documents(embedding=self.embedding,documents=docs)
        
        else:
            self.db.add_documents(documents=docs)
            
                    
    def retrieve_context(self,query:str):
        top_search= int(Settings.TOP_SEARCH)
        
        if self.db is None:
         return
        return self.db.similarity_search(query=query,k=top_search)