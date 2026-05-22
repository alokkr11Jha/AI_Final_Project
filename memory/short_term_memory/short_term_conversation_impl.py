from common.base_module import BaseModule
from collections import deque,defaultdict
from langchain_core.messages import ChatMessage
from config.settings import Settings

class ShortTermConversationImpl(BaseModule):
    
    def __init__(self):
        super().__init__()
        self.memory_size=Settings.SHORT_TERM_MEMORY_CAPACITY
        self.conversation_map=defaultdict(lambda : deque(maxlen=int(self.memory_size)))
        
        
    def add_conversation(self,session_id,role:str,response:str):
        self.logger.info("Executing add conversation method")
       
        message=ChatMessage(role=role,content=response)
        
        self.conversation_map[session_id].append(message)
        
        self.logger.info("Executed add conversation method Successfully")
    
    def get_conversation(self, session_id):
        self.logger.info(f"Fetching conversation for session id: {session_id}")
        return self.conversation_map.get(session_id)
    
    def formatted_conversation(self, session_id):
        conversation_response=self.get_conversation(session_id)

        if not conversation_response:
            return ""
        formatted_response=[]
        
        for message in conversation_response:
            formatted_response.append(f"{message.role}:{message.content}")
        return "\n".join(formatted_response)

    def clear_conversation(self,session_id):
        self.logger.info("Clearing Conversation History")
        self.conversation_map.pop(session_id,None)