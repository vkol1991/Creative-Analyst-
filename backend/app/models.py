from sqlalchemy import Column, Integer, String, DateTime, JSON, Text
from sqlalchemy.ext.declarative import declarative_base
from datetime import datetime

Base = declarative_base()

class Creative(Base):
    __tablename__ = 'creatives'
    id = Column(Integer, primary_key=True, index=True)
    source = Column(String, index=True)  # e.g., redbus, abhibus
    source_id = Column(String, nullable=True, index=True)
    media_type = Column(String, default='image')
    media_path = Column(String)
    thumbnail_path = Column(String, nullable=True)
    captured_at = Column(DateTime, default=datetime.utcnow)
    metadata = Column(JSON, nullable=True)
    hash = Column(String, nullable=True, index=True)
