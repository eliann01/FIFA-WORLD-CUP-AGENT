from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from database.connection import get_db
from services import standings_service
from utils.response import ok

router = APIRouter(prefix="/standings", tags=["standings"])


@router.get("/")
def get_standings(db: Session = Depends(get_db)):
    standings = standings_service.get_standings(db)
    return ok(standings, f"{len(standings)} group(s) found.")
