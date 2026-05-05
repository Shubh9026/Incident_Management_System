from sqlalchemy import Column, String, DateTime, Text 
from sqlalchemy.ext.declarative import declarative_base
import uuid
from datetime import datetime  

Base = declarative_base()

class Incident(Base):
    __tablename__ = "incidents"
    
    id = Column(String, primary_key=True, default = lambda: str(uuid.uuid4()))
    component = Column(String)
    status = Column(String, default = "OPEN")
    severity = Column(String)
    created_at = Column(DateTime, default = datetime.utcnow)
    resolved_at = Column(DateTime, nullable=True)
    rca = Column(Text, nullable=True)