import re
from sqlalchemy.orm import Session
from sqlalchemy import select
from app.crud.base import CRUDBase
from app.models.project import Project


def slugify(value: str) -> str:
    value = value.lower().strip()
    value = re.sub(r"[^a-z0-9]+", "-", value)
    return value.strip("-")


class CRUDProject(CRUDBase[Project, dict, dict]):
    def get_by_slug(self, db: Session, slug: str):
        return db.scalars(select(Project).where(Project.slug == slug)).first()

    def create_with_slug(self, db: Session, obj_in: dict) -> Project:
        base_slug = obj_in.get("slug") or slugify(obj_in["title"])
        slug = base_slug
        i = 1
        while self.get_by_slug(db, slug):
            i += 1
            slug = f"{base_slug}-{i}"
        obj_in["slug"] = slug
        if isinstance(obj_in.get("tech_stack"), list):
            obj_in["tech_stack"] = ",".join(obj_in["tech_stack"])
        return self.create(db, obj_in)

    def update(self, db: Session, db_obj: Project, obj_in: dict) -> Project:
        if isinstance(obj_in.get("tech_stack"), list):
            obj_in["tech_stack"] = ",".join(obj_in["tech_stack"])
        return super().update(db, db_obj, obj_in)


project_crud = CRUDProject(Project)
