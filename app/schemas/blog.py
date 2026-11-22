from datetime import datetime
from typing import Optional
from pydantic import BaseModel, ConfigDict


class BlogPostBase(BaseModel):
    title: str
    excerpt: str = ""
    content: str = ""
    cover_image_url: str = ""
    published: bool = False


class BlogPostCreate(BlogPostBase):
    slug: Optional[str] = None


class BlogPostUpdate(BaseModel):
    title: Optional[str] = None
    excerpt: Optional[str] = None
    content: Optional[str] = None
    cover_image_url: Optional[str] = None
    published: Optional[bool] = None


class BlogPostOut(BlogPostBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
    slug: str
    created_at: datetime
    updated_at: datetime
