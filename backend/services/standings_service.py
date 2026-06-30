from sqlalchemy.orm import Session
from models.team import Team, StandingEntry


def get_standings(db: Session) -> dict[str, list[StandingEntry]]:
    teams = db.query(Team).all()

    groups: dict[str, list[Team]] = {}
    for team in teams:
        groups.setdefault(team.group, []).append(team)

    result: dict[str, list[StandingEntry]] = {}
    for group_name, group_teams in sorted(groups.items()):
        ranked = sorted(
            group_teams,
            key=lambda t: (
                -t.points,
                -(t.goals_for - t.goals_against),
                -t.goals_for,
            ),
        )
        result[group_name] = [
            StandingEntry(
                rank=i + 1,
                id=t.id,
                name=t.name,
                group=t.group,
                points=t.points,
                goals_for=t.goals_for,
                goals_against=t.goals_against,
                goal_difference=t.goals_for - t.goals_against,
            )
            for i, t in enumerate(ranked)
        ]

    return result
