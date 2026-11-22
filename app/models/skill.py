from sqlalchemy import String, Integer
from sqlalchemy.orm import Mapped, mapped_column
from app.db.base_class import Base


class Skill(Base):
    """An individual skill, grouped by category, with a 0-100 proficiency."""
    __tablename__ = "skills"

    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(String(100), nullable=False)
    category: Mapped[str] = mapped_column(String(100), nullable=False)  # e.g. Backend, Frontend, DevOps
    proficiency: Mapped[int] = mapped_column(Integer, default=80)  # 0-100
    display_order: Mapped[int] = mapped_column(Integer, default=0)
