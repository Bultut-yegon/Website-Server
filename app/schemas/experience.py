from datetime import date
from typing import Optional
from pydantic import BaseModel, ConfigDict


class ExperienceBase(BaseModel):
    company: str
    role: str
    location: str = ""
    start_date: date
    end_date: Optional[date] = None
    description: str = ""
    display_order: int = 0


class ExperienceCreate(ExperienceBase):
    pass


class ExperienceUpdate(BaseModel):
    company: Optional[str] = None
    role: Optional[str] = None
    location: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    description: Optional[str] = None
    display_order: Optional[int] = None


class ExperienceOut(ExperienceBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
