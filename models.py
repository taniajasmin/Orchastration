from sqlalchemy import Column, Integer, String, Boolean, Float
from db import Base

class TemplateVersion(Base):
    __tablename__ = "template_versions"
    id = Column(Integer, primary_key=True)
    template_id = Column(String)
    version = Column(Integer)
    prompt = Column(String)
    is_active = Column(Boolean)

class ChangeRequest(Base):
    __tablename__ = "change_requests"
    id = Column(Integer, primary_key=True)
    template_id = Column(String)
    site_id = Column(String)
    requester = Column(String)
    new_prompt = Column(String)
    status = Column(String)  # Queued, Testing, Passed, Failed, Published

class TestResult(Base):
    __tablename__ = "test_results"
    id = Column(Integer, primary_key=True)
    request_id = Column(Integer)
    score = Column(Float)
    passed = Column(Boolean)
