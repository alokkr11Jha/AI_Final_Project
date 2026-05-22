from typing import Literal
from pydantic import Field,BaseModel

class RouterResponse(BaseModel):
        route: Literal['reasoning_agent','retrieval_agent','tools_agent'] = Field(...,description="Determine which route/agent should handle the query") 
