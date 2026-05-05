from sqlalchemy.orm import Session
from app.models import Incident
from app.database import signals_collection
from datetime import datetime
import json

def create_incident(db: Session, component_id: str):
    severity = "P0" if "DB" in component_id else "P2"

    incident = Incident(component=component_id, severity=severity)
    db.add(incident)
    db.commit()
    db.refresh(incident)

    return incident

def attach_signal(incident_id, signal):
    signals_collection.insert_one({
        "incident_id": incident_id,
        "component": signal["component_id"],
        "error": signal["error"],
        "timestamp": datetime.utcnow()
    })

def close_incident(db: Session, incident_id: str, rca_data):
    incident = db.query(Incident).filter(Incident.id == incident_id).first()

    if not incident:
        return "NOT_FOUND"

    if not rca_data:
        return "RCA_REQUIRED"

    incident.rca = json.dumps(rca_data.dict())
    incident.status = "CLOSED"
    incident.resolved_at = datetime.utcnow()

    db.commit()
    return "CLOSED"