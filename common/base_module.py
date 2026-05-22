from utils.logger import Logger
from abc import ABC
from langchain_groq import ChatGroq
from typing import Optional,Any


class BaseModule(ABC):
    
    def __init__(self,llm:Any=None):
        self.llm= llm

        self.logger=Logger.get_logger(self.__class__.__name__)
        self.logger.info(f"{self.__class__.__name__} initialized")