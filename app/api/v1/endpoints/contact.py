from typing import List
from fastapi import APIRouter, Depends, HTTPException, Request
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.api.deps import get_current_admin
from app.crud.crud_contact import contact_crud
from app.schemas.contact import ContactMessageCreate, ContactMessageOut

router = APIRouter()


@router.post("/", response_model=ContactMessageOut, status_code=201)
def submit_contact_message(payload: ContactMessageCreate, db: Session = Depends(get_db)):
    """Public endpoint — rate limited globally in main.py to prevent spam."""
    return contact_crud.create(db, payload.model_dump())


@router.get("/", response_model=List[ContactMessageOut], dependencies=[Depends(get_current_admin)])
def list_contact_messages(db: Session = Depends(get_db)):
    return contact_crud.get_multi(db, limit=500)


@router.delete("/{item_id}", status_code=204, dependencies=[Depends(get_current_admin)])
def delete_contact_message(item_id: int, db: Session = Depends(get_db)):
    if not contact_crud.remove(db, item_id):
        raise HTTPException(status_code=404, detail="Message not found")
