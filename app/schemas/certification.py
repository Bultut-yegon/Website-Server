from datetime import date
from typing import Optional
from pydantic import BaseModel, ConfigDict


class CertificationBase(BaseModel):
    title: str
    issuer: str
    issue_date: date
    expiry_date: Optional[date] = None
    credential_url: str = ""
    image_url: str = ""


class CertificationCreate(CertificationBase):
    pass


class CertificationUpdate(BaseModel):
    title: Optional[str] = None
    issuer: Optional[str] = None
    issue_date: Optional[date] = None
    expiry_date: Optional[date] = None
    credential_url: Optional[str] = None
    image_url: Optional[str] = None


class CertificationOut(CertificationBase):
    model_config = ConfigDict(from_attributes=True)
    id: int
