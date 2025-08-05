from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from datetime import datetime
import uuid

class NewsletterSubscriber(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    email: EmailStr
    subscribed_at: datetime = Field(default_factory=datetime.utcnow)
    confirmed: bool = Field(default=True)  # Auto-confirm for demo
    active: bool = Field(default=True)

class NewsletterSubscribeRequest(BaseModel):
    email: EmailStr

class NewsletterSubscribeResponse(BaseModel):
    success: bool
    message: str
    subscriber_id: Optional[str] = None