from fastapi import FastAPI, Depends, HTTPException, WebSocket, WebSocketDisconnect
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from typing import List

from app.database import SessionLocal, engine
from app.models import Base, Incident
from app.schemas import Signal, RCA
from app.services.debounce import should_create_new_incident
from app.services.incident_service import create_incident, attach_signal, close_incident

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# DB Dependency
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# 🔌 WebSocket Manager
class ConnectionManager:
    def __init__(self):
        self.active_connections: List[WebSocket] = []

    async def connect(self, websocket: WebSocket):
        await websocket.accept()
        self.active_connections.append(websocket)

    def disconnect(self, websocket: WebSocket):
        if websocket in self.active_connections:
            self.active_connections.remove(websocket)

    async def broadcast(self, message: dict):
        for connection in self.active_connections:
            await connection.send_json(message)

manager = ConnectionManager()

@app.websocket("/ws")
async def websocket_endpoint(websocket: WebSocket):
    await manager.connect(websocket)
    try:
        while True:
            await websocket.receive_text()
    except WebSocketDisconnect:
        manager.disconnect(websocket)

@app.get("/health")
def health():
    return {"status": "ok"}

# 🚨 INGEST SIGNAL
@app.post("/ingest")
async def ingest(signal: Signal, db: Session = Depends(get_db)):

    create_new = should_create_new_incident(signal.component_id)

    if create_new:
        incident = create_incident(db, signal.component_id)
    else:
        incident = db.query(Incident)\
            .filter(Incident.component == signal.component_id)\
            .order_by(Incident.created_at.desc())\
            .first()

    attach_signal(incident.id, signal.dict())

    # 🔥 Broadcast update
    await manager.broadcast({
        "type": "NEW_SIGNAL",
        "incident_id": incident.id
    })

    return {"incident_id": incident.id}

# 📋 Get incidents
@app.get("/incidents")
def get_incidents(db: Session = Depends(get_db)):
    return db.query(Incident).all()

# 🔍 Get single incident
@app.get("/incident/{incident_id}")
def get_incident(incident_id: str, db: Session = Depends(get_db)):
    incident = db.query(Incident).filter(Incident.id == incident_id).first()

    if not incident:
        raise HTTPException(status_code=404, detail="Incident not found")

    return incident

# 🧾 RCA
@app.post("/incident/{incident_id}/rca")
async def add_rca(incident_id: str, rca: RCA, db: Session = Depends(get_db)):

    result = close_incident(db, incident_id, rca)

    if result == "NOT_FOUND":
        raise HTTPException(status_code=404, detail="Incident not found")
    if result == "RCA_REQUIRED":
        raise HTTPException(status_code=400, detail="RCA required")

    await manager.broadcast({
        "type": "INCIDENT_CLOSED",
        "incident_id": incident_id
    })

    return {"message": "Closed"}