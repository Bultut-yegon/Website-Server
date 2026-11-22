from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.api.deps import get_current_admin
from app.crud.crud_experience import experience_crud
from app.schemas.experience import ExperienceCreate, ExperienceUpdate, ExperienceOut

router = APIRouter()


@router.get("/", response_model=List[ExperienceOut])
def list_experience(db: Session = Depends(get_db)):
    return experience_crud.get_multi(db, limit=200)


@router.post("/", response_model=ExperienceOut, status_code=201, dependencies=[Depends(get_current_admin)])
def create_experience(payload: ExperienceCreate, db: Session = Depends(get_db)):
    return experience_crud.create(db, payload.model_dump())


@router.patch("/{item_id}", response_model=ExperienceOut, dependencies=[Depends(get_current_admin)])
def update_experience(item_id: int, payload: ExperienceUpdate, db: Session = Depends(get_db)):
    obj = experience_crud.get(db, item_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Experience not found")
    return experience_crud.update(db, obj, payload.model_dump(exclude_unset=True))


@router.delete("/{item_id}", status_code=204, dependencies=[Depends(get_current_admin)])
def delete_experience(item_id: int, db: Session = Depends(get_db)):
    if not experience_crud.remove(db, item_id):
        raise HTTPException(status_code=404, detail="Experience not found")
