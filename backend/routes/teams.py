from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db
from models.team import TeamCreate
from services import team_service
from utils.response import ok

router = APIRouter(prefix="/teams", tags=["teams"])


@router.get("/")
def get_teams(db: Session = Depends(get_db)):
    teams = team_service.get_all_teams(db)
    return ok(teams, f"{len(teams)} team(s) found.")


@router.post("/", status_code=201)
def add_team(team: TeamCreate, db: Session = Depends(get_db)):
    existing = team_service.get_team_by_name(db, team.name)
    if existing:
        raise HTTPException(status_code=409, detail=f"Team '{team.name}' already exists.")
    created = team_service.create_team(db, team)
    return ok(created, f"Team '{created.name}' created.")
