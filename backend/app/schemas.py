from pydantic import BaseModel

class Signal(BaseModel):
    component_id: str
    error: str

class RCA(BaseModel):
    root_cause: str
    fix: str
    prevention: str
    start_time: str
    end_time: str