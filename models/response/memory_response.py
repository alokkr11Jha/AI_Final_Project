from pydantic import BaseModel
from typing import Optional

class MemoryResponse(BaseModel):
    should_store:Optional[bool]