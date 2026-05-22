from langchain_community.document_loaders import WebBaseLoader,PyPDFLoader, WikipediaLoader,ArxivLoader
from typing import List
from langchain_core.documents import Document

class IngestionService:
    
    ## taking list of urls in input and flattening the documents into a single list
    def add_context_from_web(self, url) -> List[Document]:
        try:
            documents=WebBaseLoader(url).load()
            return documents

        except Exception as ex:
            raise ValueError(f'Failed to load documents from url: {str(ex)}')
    
    def add_context_from_pdf(self, path:str) -> List[Document]:
        try:
            loader=PyPDFLoader(file_path=path)
            documents= loader.load()
            return documents

        except Exception as ex:
            raise ValueError(f'Failed to load documents from pdf: {str(ex)}')        
    
    def add_context_from_wikipedia(self,topic:str) -> List[Document]:
        try:
            loader= WikipediaLoader(query=topic,doc_content_chars_max=500)
            documents=loader.load()
            return documents

        except Exception as ex:
            raise ValueError(f'Failed to load documents from wikipedia: {str(ex)}')  
          
    def add_context_from_arxiv(self,paper:str) -> List[Document]:
        try:
            loader= ArxivLoader(query=paper,doc_content_chars_max=500)
            documents=loader.load()
            return documents
    
        except Exception as ex:
            raise ValueError(f'Failed to load documents from Arxiv: {str(ex)}')
        