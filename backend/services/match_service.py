from fastapi import HTTPException
from sqlalchemy.orm import Session, joinedload
from models.match import Match, MatchCreate
from models.team import Team


def get_match_by_id(db: Session, match_id: int) -> Match | None:
    return (
        db.query(Match)
        .options(joinedload(Match.team_a), joinedload(Match.team_b))
        .filter(Match.id == match_id)
        .first()
    )


def get_all_matches(db: Session) -> list[Match]:
    return (
        db.query(Match)
        .options(joinedload(Match.team_a), joinedload(Match.team_b))
        .all()
    )


def create_match(db: Session, data: MatchCreate) -> Match:
    match = Match(team_a_id=data.team_a_id, team_b_id=data.team_b_id, stage=data.stage)
    db.add(match)
    db.commit()
    # Re-fetch with relationships eager-loaded so the caller gets full team objects.
    return get_match_by_id(db, match.id)


def update_match_result(db: Session, match_id: int, score_a: int, score_b: int) -> Match:
    match = (
        db.query(Match)
        .options(joinedload(Match.team_a), joinedload(Match.team_b))
        .filter(Match.id == match_id)
        .first()
    )
    if not match:
        raise HTTPException(status_code=404, detail=f"Match {match_id} not found.")

    team_a = db.query(Team).filter(Team.id == match.team_a_id).first()
    team_b = db.query(Team).filter(Team.id == match.team_b_id).first()

    # If the match was already played, reverse the old stats first
    if match.played:
        _adjust_stats(team_a, team_b, match.score_a, match.score_b, sign=-1)

    _adjust_stats(team_a, team_b, score_a, score_b, sign=1)

    match.score_a = score_a
    match.score_b = score_b
    match.played = True

    db.commit()
    db.refresh(match)
    return match


# ── helpers ───────────────────────────────────────────────────────────────────

def _adjust_stats(team_a: Team, team_b: Team, score_a: int, score_b: int, sign: int) -> None:
    """Apply or reverse goals and points for both teams.

    sign=+1 to apply a result, sign=-1 to undo it.
    """
    team_a.goals_for += sign * score_a
    team_a.goals_against += sign * score_b
    team_b.goals_for += sign * score_b
    team_b.goals_against += sign * score_a

    if score_a > score_b:       # team_a wins
        team_a.points += sign * 3
    elif score_b > score_a:     # team_b wins
        team_b.points += sign * 3
    else:                       # draw
        team_a.points += sign * 1
        team_b.points += sign * 1
