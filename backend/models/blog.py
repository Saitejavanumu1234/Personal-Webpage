from pydantic import BaseModel, Field, HttpUrl
from typing import List, Optional
from datetime import datetime
import uuid

class BlogAuthor(BaseModel):
    name: str
    avatar: HttpUrl

class BlogPost(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    title: str = Field(..., min_length=5, max_length=200)
    slug: str
    excerpt: str = Field(..., max_length=300)
    content: str
    image: HttpUrl
    author: BlogAuthor
    published_at: datetime
    category: str
    tags: List[str] = []
    comments_count: int = Field(default=0)
    status: str = Field(default="published")  # draft, published

class BlogPostsResponse(BaseModel):
    posts: List[BlogPost]
    total: int
    page: int
    limit: int