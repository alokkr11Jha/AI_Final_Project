from typing import TypedDict,Optional

class GraphState(TypedDict, total=False):
    
    query:str
    context: Optional[str]
    tool_response: Optional[str]
    response: Optional[str]
    route: Optional[str]
    tool_used:Optional[str]
    long_term_memory_context:Optional[str]
    short_term_memory_context:Optional[str]
    
    planner: Optional[list]
    current_step: Optional[int]
    completed_steps: Optional[list]
    failed_steps: Optional[list]
    
    dependecies: Optional[dict]
    execution_resuls: Optional[dict]
    
    aggregated_context: Optional[str]   