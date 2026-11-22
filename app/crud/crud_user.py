from sqlalchemy.orm import Session
from sqlalchemy import select
from app.models.user import AdminUser


def get_by_email(db: Session, email: str):
    return db.scalars(select(AdminUser).where(AdminUser.email == email)).first()
