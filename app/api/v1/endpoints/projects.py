from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.api.deps import get_current_admin
from app.crud.crud_project import project_crud
from app.schemas.project import ProjectCreate, ProjectUpdate, ProjectOut

router = APIRouter()


@router.get("/", response_model=List[ProjectOut])
def list_projects(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return project_crud.get_multi(db, skip=skip, limit=limit)


@router.get("/{slug}", response_model=ProjectOut)
def get_project(slug: str, db: Session = Depends(get_db)):
    obj = project_crud.get_by_slug(db, slug)
    if not obj:
        raise HTTPException(status_code=404, detail="Project not found")
    return obj


@router.post("/", response_model=ProjectOut, status_code=201, dependencies=[Depends(get_current_admin)])
def create_project(payload: ProjectCreate, db: Session = Depends(get_db)):
    return project_crud.create_with_slug(db, payload.model_dump())


@router.patch("/{project_id}", response_model=ProjectOut, dependencies=[Depends(get_current_admin)])
def update_project(project_id: int, payload: ProjectUpdate, db: Session = Depends(get_db)):
    obj = project_crud.get(db, project_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Project not found")
    return project_crud.update(db, obj, payload.model_dump(exclude_unset=True))


@router.delete("/{project_id}", status_code=204, dependencies=[Depends(get_current_admin)])
def delete_project(project_id: int, db: Session = Depends(get_db)):
    if not project_crud.remove(db, project_id):
        raise HTTPException(status_code=404, detail="Project not found")
