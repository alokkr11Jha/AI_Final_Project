from common.base_module import BaseModule
from langchain_community.vectorstores import FAISS
from services.rag.embedder import Embedder
from models.response.memory_extracted_response import MemoryExtractedResponse
from langchain_core.documents import Document
import os

class MemoryStore(BaseModule):
    
    def __init__(self,embedder:Embedder,llm):
        super().__init__(llm)
        self.embedding_model=embedder.get_embedding_model()
        if os.path.exists("memory_faiss_index"):
            self.logger.info("Loading Existing Memory Index")
            self.load_memory_index()
        else:
            self.logger.info("Creating New Memory Index")
            self.vectorstore= FAISS.from_texts(
            texts=["initial_memory"],
            embedding=self.embedding_model
        )
    
    def store_memory(self,memoryExtractedResponse:MemoryExtractedResponse):
        
        self.logger.info("Executing Store Memory Method")
        
        if (not memoryExtractedResponse.memory or memoryExtractedResponse.memory=="NONE"):
            return
        
        document = Document(page_content=memoryExtractedResponse.memory,metadata={
            "category":memoryExtractedResponse.category,
            "importance":memoryExtractedResponse.importance
        })
        self.vectorstore.add_documents([document])
        self.save_memory_index()
        self.logger.info("Memory Stored Successfully")
    
    def save_memory_index(self,path: str = "memory_faiss_index"):
        self.vectorstore.save_local(path)

    def load_memory_index(self,path: str = "memory_faiss_index"):
        self.vectorstore = FAISS.load_local(path,self.embedding_model,allow_dangerous_deserialization=True)

