from sqlalchemy.orm import Session
from models.team import Team
from models.match import Match
from services.match_service import update_match_result


def seed_database(db: Session) -> None:
    if db.query(Team).count() > 0:
        return

    brazil = Team(name="Brazil", group="A")
    germany = Team(name="Germany", group="A")
    argentina = Team(name="Argentina", group="A")
    france = Team(name="France", group="A")
    db.add_all([brazil, germany, argentina, france])
    db.commit()
    for t in [brazil, germany, argentina, france]:
        db.refresh(t)

    m1 = Match(team_a_id=brazil.id, team_b_id=germany.id, stage="group")
    m2 = Match(team_a_id=argentina.id, team_b_id=france.id, stage="group")
    db.add_all([m1, m2])
    db.commit()
    db.refresh(m1)
    db.refresh(m2)

    # Apply results — this also updates team stats via the service
    update_match_result(db, m1.id, score_a=2, score_b=0)   # Brazil beats Germany 2-0
    update_match_result(db, m2.id, score_a=1, score_b=1)   # Argentina draws France 1-1
