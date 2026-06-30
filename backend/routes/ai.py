from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from database.connection import get_db
from services.match_service import get_match_by_id
from services.team_service import get_team_by_id
from ai_agents.match_summarizer import generate_match_summary
from ai_agents.match_predictor import predict_match
from ai_agents.form_simulator import simulate_form
from utils.response import ok

router = APIRouter(prefix="/ai", tags=["ai"])


@router.get("/match-summary/{match_id}")
def match_summary(match_id: int, db: Session = Depends(get_db)):
    match = get_match_by_id(db, match_id)
    if not match:
        raise HTTPException(status_code=404, detail=f"Match {match_id} not found.")

    summary = generate_match_summary(match, match.team_a, match.team_b)
    form_a  = simulate_form(match.team_a)
    form_b  = simulate_form(match.team_b)

    data = {
        "match_id": match.id,
        "team_a":   match.team_a.name,
        "team_b":   match.team_b.name,
        "score":    f"{match.score_a}–{match.score_b}" if match.played else None,
        "stage":    match.stage,
        "played":   match.played,
        "summary":  summary,
        "form": {
            match.team_a.name: {"form": form_a["form"], "label": form_a["label"]},
            match.team_b.name: {"form": form_b["form"], "label": form_b["label"]},
        },
    }
    return ok(data, "Match summary generated.")


@router.get("/predict/{team_a_id}/{team_b_id}")
def predict(team_a_id: int, team_b_id: int, db: Session = Depends(get_db)):
    if team_a_id == team_b_id:
        raise HTTPException(status_code=400, detail="A team cannot play against itself.")

    team_a = get_team_by_id(db, team_a_id)
    team_b = get_team_by_id(db, team_b_id)

    if not team_a:
        raise HTTPException(status_code=404, detail=f"Team {team_a_id} not found.")
    if not team_b:
        raise HTTPException(status_code=404, detail=f"Team {team_b_id} not found.")

    prediction = predict_match(team_a, team_b)
    return ok(prediction, f"Prediction: {prediction['predicted_winner']} ({prediction['confidence']}% confidence).")
