from pydantic import BaseModel, Field, HttpUrl
from typing import List, Optional
import uuid

class Client(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    name: str = Field(..., min_length=2, max_length=100)
    logo: HttpUrl
    website: Optional[HttpUrl] = None
    active: bool = Field(default=True)
    order: int = Field(default=0)

class ClientsResponse(BaseModel):
    clients: List[Client]