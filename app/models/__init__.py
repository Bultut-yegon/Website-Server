# Import all models here so Alembic / Base.metadata can discover them.
from app.models.user import AdminUser  # noqa
from app.models.project import Project  # noqa
from app.models.experience import Experience  # noqa
from app.models.skill import Skill  # noqa
from app.models.certification import Certification  # noqa
from app.models.blog import BlogPost  # noqa
from app.models.contact import ContactMessage  # noqa
