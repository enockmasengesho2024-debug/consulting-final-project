from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException, Request

from db import ConsultingDB
from models import Group, Consultant, GroupDTO, ConsultantDTO


@asynccontextmanager
async def lifespan(app: FastAPI):
    app.state.db = ConsultingDB()
    yield


app = FastAPI(lifespan=lifespan)


@app.get("/")
def home():
    return {"message": "Consulting API is running"}


@app.post("/groups", response_model=GroupDTO)
def add_group(group: Group, request: Request):
    db: ConsultingDB = request.app.state.db
    return db.add_group(group)


@app.get("/groups", response_model=list[GroupDTO])
def get_groups(request: Request):
    db: ConsultingDB = request.app.state.db
    return db.select_groups()


@app.get("/groups/{name}", response_model=GroupDTO)
def get_group(name: str, request: Request):
    db: ConsultingDB = request.app.state.db
    group = db.select_group(name)

    if group is None:
        raise HTTPException(status_code=404, detail="Group not found")

    return group


@app.put("/groups", response_model=GroupDTO)
def update_group(group: Group, request: Request):
    db: ConsultingDB = request.app.state.db
    updated_group = db.update_group(group)

    if updated_group is None:
        raise HTTPException(status_code=404, detail="Group not found")

    return updated_group


@app.delete("/groups/{group_id}")
def delete_group(group_id: str, request: Request):
    db: ConsultingDB = request.app.state.db
    deleted = db.delete_group(group_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Group not found")

    return {"message": "Group deleted successfully"}


@app.post("/consultants", response_model=ConsultantDTO)
def add_consultant(consultant: Consultant, request: Request):
    db: ConsultingDB = request.app.state.db
    return db.add_consultant(consultant)


@app.get("/consultants", response_model=list[ConsultantDTO])
def get_consultants(request: Request):
    db: ConsultingDB = request.app.state.db
    return db.select_consultants()


@app.put("/consultants", response_model=ConsultantDTO)
def update_consultant(consultant: Consultant, request: Request):
    db: ConsultingDB = request.app.state.db
    updated_consultant = db.update_consultant(consultant)

    if updated_consultant is None:
        raise HTTPException(status_code=404, detail="Consultant not found")

    return updated_consultant


@app.delete("/consultants/{consultant_id}")
def delete_consultant(consultant_id: str, request: Request):
    db: ConsultingDB = request.app.state.db
    deleted = db.delete_consultant(consultant_id)

    if not deleted:
        raise HTTPException(status_code=404, detail="Consultant not found")

    return {"message": "Consultant deleted successfully"}