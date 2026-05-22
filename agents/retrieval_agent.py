from services.rag.rag_service import RAGService
from common.base_module import BaseModule

class RetrievalAgent(BaseModule):
        
    def __init__(self, llm,
                 rag_service: RAGService):
        super().__init__(llm)
        self.rag_service=rag_service
    
    def add_pdf_context(self,pdf_path:str):
        self.logger.info("Adding PDF")
        self.rag_service.ingest_from_pdf(pdf_path)

    def add_web_context(self,url:str):
        self.logger.info("Adding Url")
        self.rag_service.ingest_from_web(url)
        
    def add_wiki_context(self,topic:str):
        self.logger.info("Adding Wikipedia context")
        self.rag_service.ingest_from_wikipedia(topic)
        
    def add_arxiv_context(self,paper_name:str):
        self.logger.info("Adding Arxiv context")
        self.rag_service.ingest_from_arxiv(paper_name)
    
    def execute(self,query:str):
        self.logger.info("Executing Retrieval Agent")
        query_context=self.get_context_for_user_query(query)
        self.logger.info("Executing Retrieval Agent....")
        return {"context":query_context}
       
    def get_context_for_user_query(self,query:str):
        return self.rag_service.retrieve_query(query)