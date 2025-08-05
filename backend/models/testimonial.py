from pydantic import BaseModel, Field, HttpUrl
from typing import List
from datetime import datetime
import uuid

class Testimonial(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    text: str = Field(..., min_length=10, max_length=500)
    author: str = Field(..., min_length=2, max_length=100)
    company: str = Field(..., min_length=2, max_length=100)
    avatar: HttpUrl
    rating: int = Field(default=5, ge=1, le=5)
    featured: bool = Field(default=False)
    approved: bool = Field(default=True)
    created_at: datetime = Field(default_factory=datetime.utcnow)

class TestimonialsResponse(BaseModel):
    testimonials: List[Testimonial]