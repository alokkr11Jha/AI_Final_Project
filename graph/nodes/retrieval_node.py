from agents.retrieval_agent import RetrievalAgent


class RetrievalNode:

    def __init__(self,retrieval_agent:RetrievalAgent):
        self.retrieval_agent=retrieval_agent
        
    def execute(self,state):
       query=state["query"]
       
       response= self.retrieval_agent.execute(query)
       
       return {
           "context":response["context"]
       }