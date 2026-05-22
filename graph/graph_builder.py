from langgraph.graph import StateGraph,START,END
from graph.graph_state import GraphState
from graph.nodes.reasoning_node import ReasoningNode
from graph.nodes.router_node import RouterNode
from graph.nodes.retrieval_node import RetrievalNode
from graph.nodes.tool_node import ToolNode


class GraphBuilder:
    
    def __init__(self,router_node:RouterNode,tools_node:ToolNode, retrieval_node:RetrievalNode, reasoning_node:ReasoningNode):
       self.router_node=router_node
       self.tools_node=tools_node
       self.retrieval_node=retrieval_node
       self.reasoning_node=reasoning_node
       self.workflow=StateGraph(GraphState)  
       self.build_graph()  
       self.graph= self.workflow.compile()
        
    def build_graph(self):
                
        self.workflow.add_node("router",self.router_node.execute)
        self.workflow.add_node("tools",self.tools_node.execute)
        self.workflow.add_node("retrieval",self.retrieval_node.execute)
        self.workflow.add_node("reasoning",self.reasoning_node.execute)

        self.workflow.add_edge(START,"router")
        self.workflow.add_conditional_edges("router",self.route_query,{
            "tools_agent": "tools",
            "retrieval_agent":"retrieval",
            "reasoning_agent":"reasoning"
        })
        
        self.workflow.add_edge("tools","reasoning")
        self.workflow.add_edge("retrieval","reasoning")
        self.workflow.add_edge("reasoning",END)
       
        
    
    def route_query(self, state:GraphState):
        return state.get("route")  
    
    async def execute(self,query:str="", long_term_memory_context="",short_term_memory_context=""):
    
        initial_state:GraphState={
            "query":query,
            "long_term_memory_context":long_term_memory_context,
            "short_term_memory_context":short_term_memory_context
        }
        result=await self.graph.ainvoke(initial_state)
        
        response_stream= result.get("response")
        if not response_stream:
            return
        async for chunk in response_stream:
            if chunk:
                yield chunk
        
        