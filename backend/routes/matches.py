from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db
from models.match import MatchCreate, MatchResultUpdate
from services import match_service, team_service
from utils.response import ok

router = APIRouter(prefix="/matches", tags=["matches"])


@router.get("/")
def get_matches(db: Session = Depends(get_db)):
    matches = match_service.get_all_matches(db)
    return ok(matches, f"{len(matches)} match(es) found.")


@router.post("/", status_code=201)
def create_match(data: MatchCreate, db: Session = Depends(get_db)):
    if not team_service.get_team_by_id(db, data.team_a_id):
        raise HTTPException(status_code=404, detail=f"Team {data.team_a_id} not found.")
    if not team_service.get_team_by_id(db, data.team_b_id):
        raise HTTPException(status_code=404, detail=f"Team {data.team_b_id} not found.")
    if data.team_a_id == data.team_b_id:
        raise HTTPException(status_code=400, detail="A team cannot play against itself.")
    match = match_service.create_match(db, data)
    return ok(match, "Match created.")


@router.put("/{match_id}/result")
def update_result(match_id: int, body: MatchResultUpdate, db: Session = Depends(get_db)):
    match = match_service.update_match_result(db, match_id, body.score_a, body.score_b)
    return ok(match, f"Match {match_id} result updated.")
