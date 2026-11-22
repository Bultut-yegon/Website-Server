from sqlalchemy.orm import Session
from sqlalchemy import select
from app.crud.base import CRUDBase
from app.crud.crud_project import slugify
from app.models.blog import BlogPost


class CRUDBlogPost(CRUDBase[BlogPost, dict, dict]):
    def get_by_slug(self, db: Session, slug: str):
        return db.scalars(select(BlogPost).where(BlogPost.slug == slug)).first()

    def create_with_slug(self, db: Session, obj_in: dict) -> BlogPost:
        base_slug = obj_in.get("slug") or slugify(obj_in["title"])
        slug = base_slug
        i = 1
        while self.get_by_slug(db, slug):
            i += 1
            slug = f"{base_slug}-{i}"
        obj_in["slug"] = slug
        return self.create(db, obj_in)


blog_crud = CRUDBlogPost(BlogPost)
