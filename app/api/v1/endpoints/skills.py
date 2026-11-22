from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.api.deps import get_current_admin
from app.crud.crud_skill import skill_crud
from app.schemas.skill import SkillCreate, SkillUpdate, SkillOut

router = APIRouter()


@router.get("/", response_model=List[SkillOut])
def list_skills(db: Session = Depends(get_db)):
    return skill_crud.get_multi(db, limit=200)


@router.post("/", response_model=SkillOut, status_code=201, dependencies=[Depends(get_current_admin)])
def create_skill(payload: SkillCreate, db: Session = Depends(get_db)):
    return skill_crud.create(db, payload.model_dump())


@router.patch("/{item_id}", response_model=SkillOut, dependencies=[Depends(get_current_admin)])
def update_skill(item_id: int, payload: SkillUpdate, db: Session = Depends(get_db)):
    obj = skill_crud.get(db, item_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Skill not found")
    return skill_crud.update(db, obj, payload.model_dump(exclude_unset=True))


@router.delete("/{item_id}", status_code=204, dependencies=[Depends(get_current_admin)])
def delete_skill(item_id: int, db: Session = Depends(get_db)):
    if not skill_crud.remove(db, item_id):
        raise HTTPException(status_code=404, detail="Skill not found")
