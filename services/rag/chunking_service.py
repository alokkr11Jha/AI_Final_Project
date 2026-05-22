from langchain_classic.text_splitter import RecursiveCharacterTextSplitter
from typing import List
from langchain_core.documents import Document

class ChunkingService:
    
    def split_documents(self,docs)-> List[Document]:
        text_splitter=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=100)
        return text_splitter.split_documents(docs)