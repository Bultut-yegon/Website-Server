from app.crud.base import CRUDBase
from app.models.contact import ContactMessage

contact_crud = CRUDBase(ContactMessage)
