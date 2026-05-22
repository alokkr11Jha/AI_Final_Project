from services.rag.vectorstore import VectorStore

class Retriever:
    
    def __init__(self,vector_store:VectorStore):
        self.vector_store=vector_store
    
    def retrieve_context(self,query:str):
        return self.vector_store.retrieve_context(query=query)
        