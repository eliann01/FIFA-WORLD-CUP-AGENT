from sqlalchemy import Column, Integer, String
from pydantic import BaseModel
from database.connection import Base


class Team(Base):
    __tablename__ = "teams"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    group = Column("group_name", String, nullable=False)
    points = Column(Integer, default=0, nullable=False)
    goals_for = Column(Integer, default=0, nullable=False)
    goals_against = Column(Integer, default=0, nullable=False)


class TeamCreate(BaseModel):
    name: str
    group: str


class TeamResponse(BaseModel):
    id: int
    name: str
    group: str
    points: int
    goals_for: int
    goals_against: int

    model_config = {"from_attributes": True}


class StandingEntry(BaseModel):
    rank: int
    id: int
    name: str
    group: str
    points: int
    goals_for: int
    goals_against: int
    goal_difference: int
