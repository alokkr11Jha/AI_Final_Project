from langchain_community.vectorstores import FAISS
from services.rag.embedder import Embedder
from common.base_module import BaseModule

class MemoryRetriever(BaseModule):
    def __init__(self,embedder: Embedder,vectorstore: FAISS):
        self.embedding_model = (embedder.get_embedding_model())
        self.vectorstore = vectorstore

    def retrieve_memory(self,query: str,k: int = 3):
                
        docs = self.vectorstore.similarity_search(query=query,k=k)
        if not docs:
            return ""
        memories = []
        
        for doc in docs:
            memory = doc.page_content.strip()
            category = doc.metadata.get("category","other")
            importance = doc.metadata.get("importance",1)
            formatted_memory = (
                f"Memory: {memory}\n"
                f"Category: {category}\n"
                f"Importance: {importance}"
            )
            memories.append(formatted_memory)
        return "\n\n".join(memories)