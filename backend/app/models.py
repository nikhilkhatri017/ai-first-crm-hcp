from sqlalchemy import Column, Integer, String, Text, DateTime, JSON
from sqlalchemy.sql import func

from app.database import Base


class Interaction(Base):
    __tablename__ = "interactions"

    id = Column(Integer, primary_key=True, index=True)
    hcp_name = Column(String(255), nullable=True)
    interaction_type = Column(String(100), nullable=True)
    interaction_date = Column(String(50), nullable=True)
    interaction_time = Column(String(50), nullable=True)
    attendees = Column(JSON, nullable=True)
    topics_discussed = Column(Text, nullable=True)
    materials_shared = Column(JSON, nullable=True)
    samples_distributed = Column(JSON, nullable=True)
    sentiment = Column(String(50), nullable=True)
    outcomes = Column(Text, nullable=True)
    follow_up_actions = Column(Text, nullable=True)
    suggested_followups = Column(JSON, nullable=True)
    compliance_status = Column(String(100), nullable=True)
    compliance_warnings = Column(JSON, nullable=True)
    summary = Column(Text, nullable=True)
    raw_notes = Column(Text, nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())