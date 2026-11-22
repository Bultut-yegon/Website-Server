from typing import List
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.api.deps import get_current_admin
from app.crud.crud_blog import blog_crud
from app.schemas.blog import BlogPostCreate, BlogPostUpdate, BlogPostOut

router = APIRouter()


@router.get("/", response_model=List[BlogPostOut])
def list_posts(published_only: bool = True, db: Session = Depends(get_db)):
    posts = blog_crud.get_multi(db, limit=200)
    if published_only:
        posts = [p for p in posts if p.published]
    return posts


@router.get("/{slug}", response_model=BlogPostOut)
def get_post(slug: str, db: Session = Depends(get_db)):
    obj = blog_crud.get_by_slug(db, slug)
    if not obj:
        raise HTTPException(status_code=404, detail="Post not found")
    return obj


@router.post("/", response_model=BlogPostOut, status_code=201, dependencies=[Depends(get_current_admin)])
def create_post(payload: BlogPostCreate, db: Session = Depends(get_db)):
    return blog_crud.create_with_slug(db, payload.model_dump())


@router.patch("/{item_id}", response_model=BlogPostOut, dependencies=[Depends(get_current_admin)])
def update_post(item_id: int, payload: BlogPostUpdate, db: Session = Depends(get_db)):
    obj = blog_crud.get(db, item_id)
    if not obj:
        raise HTTPException(status_code=404, detail="Post not found")
    return blog_crud.update(db, obj, payload.model_dump(exclude_unset=True))


@router.delete("/{item_id}", status_code=204, dependencies=[Depends(get_current_admin)])
def delete_post(item_id: int, db: Session = Depends(get_db)):
    if not blog_crud.remove(db, item_id):
        raise HTTPException(status_code=404, detail="Post not found")
