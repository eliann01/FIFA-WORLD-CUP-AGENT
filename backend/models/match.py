from sqlalchemy import Boolean, Column, ForeignKey, Integer, String
from sqlalchemy.orm import relationship
from pydantic import BaseModel
from database.connection import Base


class Match(Base):
    __tablename__ = "matches"

    id = Column(Integer, primary_key=True, index=True)
    team_a_id = Column(Integer, ForeignKey("teams.id"), nullable=False)
    team_b_id = Column(Integer, ForeignKey("teams.id"), nullable=False)
    score_a = Column(Integer, nullable=True)
    score_b = Column(Integer, nullable=True)
    stage = Column(String, nullable=False)
    played = Column(Boolean, default=False, nullable=False)

    team_a = relationship("Team", foreign_keys=[team_a_id])
    team_b = relationship("Team", foreign_keys=[team_b_id])


# ── Pydantic schemas ──────────────────────────────────────────────────────────

class TeamBrief(BaseModel):
    id: int
    name: str
    model_config = {"from_attributes": True}


class MatchCreate(BaseModel):
    team_a_id: int
    team_b_id: int
    stage: str


class MatchResultUpdate(BaseModel):
    score_a: int
    score_b: int


class MatchResponse(BaseModel):
    id: int
    team_a: TeamBrief
    team_b: TeamBrief
    score_a: int | None
    score_b: int | None
    stage: str
    played: bool

    model_config = {"from_attributes": True}
