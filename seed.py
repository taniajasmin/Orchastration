from db import engine
from models import Base, TemplateVersion, ChangeRequest
from sqlalchemy.orm import Session

Base.metadata.create_all(engine)
db = Session(engine)

db.add(TemplateVersion(
    template_id="SOAP",
    version=1,
    prompt="Write a medical SOAP note.",
    is_active=True
))

db.add(ChangeRequest(
    template_id="SOAP",
    site_id="AlphaMed",
    requester="Dr Lee",
    new_prompt="Write a detailed SOAP note including social history.",
    status="Queued"
))

db.commit()
