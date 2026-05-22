from typing import Literal
from pydantic import Field, BaseModel

class ToolNameResponse(BaseModel):
    tool_name: Literal[
        'wikipedia_search',
        'internet_search',
        'arxiv_search'
    ]=Field(..., description='Determine the tool name from query')