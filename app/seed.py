"""
Idempotent seed script — populates the database with an admin user and
FIVE PLACEHOLDER PROJECTS so the frontend has something to render out
of the box. Replace the project entries with real project data later
(or use the admin dashboard once it's built).

Run with:
    python -m app.seed
"""
from datetime import date

from app.db.session import SessionLocal, engine
from app.db.base_class import Base
import app.models  # noqa: F401
from app.core.config import settings
from app.core.security import hash_password
from app.crud.crud_user import get_by_email
from app.models.user import AdminUser
from app.crud.crud_project import project_crud
from app.crud.crud_experience import experience_crud
from app.crud.crud_skill import skill_crud
from app.crud.crud_certification import certification_crud

DUMMY_PROJECTS = [
    {
        "title": "Placeholder Project One",
        "summary": "Short one-line summary of dummy project one — replace with real copy.",
        "description": "Longer description of dummy project one. Explain the problem, your "
                        "approach, and the impact. This is placeholder text only.",
        "tech_stack": ["React", "FastAPI", "PostgreSQL"],
        "image_url": "https://placehold.co/800x500?text=Project+One",
        "repo_url": "https://github.com/example/project-one",
        "live_url": "https://example.com/project-one",
        "featured": True,
        "display_order": 1,
    },
    {
        "title": "Placeholder Project Two",
        "summary": "Short one-line summary of dummy project two — replace with real copy.",
        "description": "Longer description of dummy project two goes here.",
        "tech_stack": ["Python", "Django", "Redis"],
        "image_url": "https://placehold.co/800x500?text=Project+Two",
        "repo_url": "https://github.com/example/project-two",
        "live_url": "https://example.com/project-two",
        "featured": True,
        "display_order": 2,
    },
    {
        "title": "Placeholder Project Three",
        "summary": "Short one-line summary of dummy project three — replace with real copy.",
        "description": "Longer description of dummy project three goes here.",
        "tech_stack": ["TypeScript", "AWS", "Docker"],
        "image_url": "https://placehold.co/800x500?text=Project+Three",
        "repo_url": "https://github.com/example/project-three",
        "live_url": "https://example.com/project-three",
        "featured": False,
        "display_order": 3,
    },
    {
        "title": "Placeholder Project Four",
        "summary": "Short one-line summary of dummy project four — replace with real copy.",
        "description": "Longer description of dummy project four goes here.",
        "tech_stack": ["Java", "Kubernetes", "Jenkins"],
        "image_url": "https://placehold.co/800x500?text=Project+Four",
        "repo_url": "https://github.com/example/project-four",
        "live_url": "https://example.com/project-four",
        "featured": False,
        "display_order": 4,
    },
    {
        "title": "Placeholder Project Five",
        "summary": "Short one-line summary of dummy project five — replace with real copy.",
        "description": "Longer description of dummy project five goes here.",
        "tech_stack": ["TensorFlow", "Python", "MongoDB"],
        "image_url": "https://placehold.co/800x500?text=Project+Five",
        "repo_url": "https://github.com/example/project-five",
        "live_url": "https://example.com/project-five",
        "featured": False,
        "display_order": 5,
    },
]

DUMMY_EXPERIENCE = [
    {
        "company": "Placeholder Company Inc.",
        "role": "Senior Software Engineer",
        "location": "Nairobi, Kenya (Remote)",
        "start_date": date(2022, 1, 1),
        "end_date": None,
        "description": "Placeholder responsibility bullet points — replace with real experience.",
        "display_order": 1,
    },
]

DUMMY_SKILLS = [
    {"name": "Python", "category": "Backend", "proficiency": 90, "display_order": 1},
    {"name": "FastAPI", "category": "Backend", "proficiency": 88, "display_order": 2},
    {"name": "React", "category": "Frontend", "proficiency": 85, "display_order": 3},
    {"name": "TypeScript", "category": "Frontend", "proficiency": 82, "display_order": 4},
    {"name": "AWS", "category": "DevOps", "proficiency": 78, "display_order": 5},
    {"name": "Docker", "category": "DevOps", "proficiency": 80, "display_order": 6},
]

DUMMY_CERTS = [
    {
        "title": "Placeholder Certification",
        "issuer": "Placeholder Issuer",
        "issue_date": date(2024, 1, 1),
        "expiry_date": None,
        "credential_url": "https://example.com/credential",
        "image_url": "https://placehold.co/200x200?text=Cert",
    },
]


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if not get_by_email(db, settings.FIRST_ADMIN_EMAIL):
            admin = AdminUser(
                email=settings.FIRST_ADMIN_EMAIL,
                hashed_password=hash_password(settings.FIRST_ADMIN_PASSWORD),
                full_name="Brian Chepyegon",
            )
            db.add(admin)
            db.commit()
            print(f"Created admin user: {settings.FIRST_ADMIN_EMAIL}")
        else:
            print("Admin user already exists, skipping.")

        if not project_crud.get_multi(db, limit=1):
            for p in DUMMY_PROJECTS:
                project_crud.create_with_slug(db, dict(p))
            print(f"Seeded {len(DUMMY_PROJECTS)} dummy projects.")
        else:
            print("Projects already exist, skipping.")

        if not experience_crud.get_multi(db, limit=1):
            for e in DUMMY_EXPERIENCE:
                experience_crud.create(db, dict(e))
            print("Seeded dummy experience.")

        if not skill_crud.get_multi(db, limit=1):
            for s in DUMMY_SKILLS:
                skill_crud.create(db, dict(s))
            print("Seeded dummy skills.")

        if not certification_crud.get_multi(db, limit=1):
            for c in DUMMY_CERTS:
                certification_crud.create(db, dict(c))
            print("Seeded dummy certification.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
