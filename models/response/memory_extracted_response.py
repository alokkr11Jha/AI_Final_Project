from pydantic import BaseModel
from typing import Optional

class MemoryExtractedResponse(BaseModel):
    memory:Optional[str]
    category:Optional[str]
    importance:Optional[int]