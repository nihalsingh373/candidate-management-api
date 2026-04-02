from fastapi import FastAPI, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, EmailStr, field_validator
from typing import Optional
from enum import Enum
import uuid

app = FastAPI(title="Candidate Management API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# --- Enums & Models ---

class StatusEnum(str, Enum):
    applied = "applied"
    interview = "interview"
    selected = "selected"
    rejected = "rejected"

class CandidateCreate(BaseModel):
    name: str
    email: EmailStr
    skill: str
    status: StatusEnum = StatusEnum.applied

class StatusUpdate(BaseModel):
    status: StatusEnum

class Candidate(CandidateCreate):
    id: str

# --- In-memory store ---
db: dict[str, Candidate] = {}

# --- Routes ---

@app.post("/candidates", response_model=Candidate, status_code=201)
def create_candidate(candidate: CandidateCreate):
    # Prevent duplicate emails
    for c in db.values():
        if c.email == candidate.email:
            raise HTTPException(status_code=400, detail="Email already exists")
    
    candidate_id = str(uuid.uuid4())
    new_candidate = Candidate(id=candidate_id, **candidate.model_dump())
    db[candidate_id] = new_candidate
    return new_candidate

@app.get("/candidates", response_model=list[Candidate])
def get_candidates(status: Optional[StatusEnum] = Query(None)):
    candidates = list(db.values())
    if status:
        candidates = [c for c in candidates if c.status == status]
    return candidates

@app.put("/candidates/{candidate_id}/status", response_model=Candidate)
def update_status(candidate_id: str, update: StatusUpdate):
    if candidate_id not in db:
        raise HTTPException(status_code=404, detail="Candidate not found")
    db[candidate_id].status = update.status
    return db[candidate_id]

@app.get("/candidates/{candidate_id}", response_model=Candidate)
def get_candidate(candidate_id: str):
    if candidate_id not in db:
        raise HTTPException(status_code=404, detail="Candidate not found")
    return db[candidate_id]

@app.delete("/candidates/{candidate_id}", status_code=204)
def delete_candidate(candidate_id: str):
    if candidate_id not in db:
        raise HTTPException(status_code=404, detail="Candidate not found")
    del db[candidate_id]
