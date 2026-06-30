from sqlalchemy.orm import Session
from models.team import Team, TeamCreate


def get_team_by_id(db: Session, team_id: int) -> Team | None:
    return db.query(Team).filter(Team.id == team_id).first()


def get_team_by_name(db: Session, name: str) -> Team | None:
    return db.query(Team).filter(Team.name == name).first()


def get_all_teams(db: Session) -> list[Team]:
    return db.query(Team).order_by(Team.group, Team.name).all()


def create_team(db: Session, team: TeamCreate) -> Team:
    db_team = Team(name=team.name, group=team.group)
    db.add(db_team)
    db.commit()
    db.refresh(db_team)
    return db_team
