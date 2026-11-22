from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.api.deps import get_current_admin
from app.crud.crud_certification import certification_crud
from app.schemas.certification import CertificationCreate, CertificationUpdate, CertificationOut

router = APIRouter()


@router.get("/", response_model=List[CertificationOut])
def list_certifications(db: Session = Depends(get_db)):
    return certification_crud.get_multi(db, limit=200)


@router.post("/", response_model=CertificationOut, status_code=201, dependencies=[Depends(get_current_admin)])
def create_certification(payload: CertificationCreate, db: Session = Depends(get_db)):
    return certification_crud.create(db, payload.model_dump())


@router.patch("/{item_id}", response_model=CertificationOut, dependencies=[Depends(get_current_admin)])
def update_certification(item_id: int, payload: CertificationUpdate, db: Session = Depends(get_db)):
    obj = certification_crud.get(db, item_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Certification not found")
    return certification_crud.update(db, obj, payload.model_dump(exclude_unset=True))


@router.delete("/{item_id}", status_code=204, dependencies=[Depends(get_current_admin)])
def delete_certification(item_id: int, db: Session = Depends(get_db)):
    if not certification_crud.remove(db, item_id):
        raise HTTPException(status_code=404, detail="Certification not found")
