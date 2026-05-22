from services.rag.embedder import Embedder
from services.rag.retriever import Retriever
from services.rag.vectorstore import VectorStore
from services.rag.chunking_service import ChunkingService
from services.rag.ingestion_service import IngestionService

class RAGService:
    
    def __init__(self,retriever:Retriever,vectorstore:VectorStore,chunkinservice: ChunkingService,ingestionService:IngestionService):
        self.retriever=retriever
        self.vectorstore=vectorstore
        self.chunkingService=chunkinservice
        self.ingestionService=ingestionService
    
    def ingest_from_web(self, url:str):
        documents=self.ingestionService.add_context_from_web(url)
        doc_list=self.chunkingService.split_documents(documents)
        self.vectorstore.add_documets(doc_list)
    
    def ingest_from_pdf(self, pdf_path:str):
        documents=self.ingestionService.add_context_from_pdf(pdf_path)
        doc_list=self.chunkingService.split_documents(documents)
        self.vectorstore.add_documets(doc_list)
        
    def ingest_from_wikipedia(self, topic:str):
        documents=self.ingestionService.add_context_from_wikipedia(topic)
        doc_list=self.chunkingService.split_documents(documents)
        self.vectorstore.add_documets(doc_list)
    
    def ingest_from_arxiv(self, paper:str):
        documents=self.ingestionService.add_context_from_arxiv(paper)
        doc_list=self.chunkingService.split_documents(documents)
        self.vectorstore.add_documets(doc_list)
        
    def retrieve_query(self,query:str):
        return self.retriever.retrieve_context(query)