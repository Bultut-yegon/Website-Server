from datetime import datetime
from typing import Optional, List
from pydantic import BaseModel, ConfigDict, field_validator


class ProjectBase(BaseModel):
    title: str
    summary: str
    description: str = ""
    tech_stack: List[str] = []
    image_url: str = ""
    repo_url: str = ""
    live_url: str = ""
    featured: bool = False
    display_order: int = 0


class ProjectCreate(ProjectBase):
    slug: Optional[str] = None


class ProjectUpdate(BaseModel):
    title: Optional[str] = None
    summary: Optional[str] = None
    description: Optional[str] = None
    tech_stack: Optional[List[str]] = None
    image_url: Optional[str] = None
    repo_url: Optional[str] = None
    live_url: Optional[str] = None
    featured: Optional[bool] = None
    display_order: Optional[int] = None


class ProjectOut(ProjectBase):
    model_config = ConfigDict(from_attributes=True)

    id: int
    slug: str
    created_at: datetime
    updated_at: datetime

    @field_validator("tech_stack", mode="before")
    @classmethod
    def split_tech_stack(cls, v):
        if isinstance(v, str):
            return [t.strip() for t in v.split(",") if t.strip()]
        return v
