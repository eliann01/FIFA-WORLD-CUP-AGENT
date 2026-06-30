"""Weighted match predictor with form analysis.

Scoring weights (applied to normalised [-1, 1] metric edges):
  Points          40% — most reliable indicator of quality
  Goal difference 30% — reflects both attack and defence
  Goals scored    20% — raw attacking output
  Recent form     10% — momentum and confidence factor

All edge values are clamped to [-1, 1] before weighting so no single
extreme metric can dominate the output unfairly.
"""

from ai_agents.form_simulator import simulate_form


def predict_match(team_a, team_b) -> dict:
    form_a = simulate_form(team_a)
    form_b = simulate_form(team_b)

    gd_a = team_a.goals_for - team_a.goals_against
    gd_b = team_b.goals_for - team_b.goals_against

    # Normalised metric edges: positive = team_a advantage, [-1, 1]
    pts_edge  = _norm_edge(team_a.points,   team_b.points)
    gd_edge   = _norm_edge(gd_a,            gd_b)
    gf_edge   = _norm_edge(team_a.goals_for, team_b.goals_for)
    form_edge = form_a["numeric"] - form_b["numeric"]   # already [-1, 1]

    total_edge = (
        pts_edge  * 0.40 +
        gd_edge   * 0.30 +
        gf_edge   * 0.20 +
        form_edge * 0.10
    )

    if abs(total_edge) < 0.05:
        predicted_winner = "Draw"
        confidence = 50
    elif total_edge > 0:
        predicted_winner = team_a.name
        confidence = _to_confidence(total_edge)
    else:
        predicted_winner = team_b.name
        confidence = _to_confidence(abs(total_edge))

    return {
        "team_a":           team_a.name,
        "team_b":           team_b.name,
        "predicted_winner": predicted_winner,
        "confidence":       confidence,
        "reasoning":        _build_reasoning(
                                team_a, team_b, gd_a, gd_b,
                                form_a, form_b,
                                pts_edge, gd_edge, gf_edge, form_edge,
                                predicted_winner,
                            ),
        "breakdown": {
            "points": _edge_block(
                team_a.name, team_b.name,
                team_a.points, team_b.points, pts_edge, "40%",
            ),
            "goal_difference": _edge_block(
                team_a.name, team_b.name,
                gd_a, gd_b, gd_edge, "30%",
            ),
            "goals_scored": _edge_block(
                team_a.name, team_b.name,
                team_a.goals_for, team_b.goals_for, gf_edge, "20%",
            ),
            "form": _edge_block(
                team_a.name, team_b.name,
                form_a["form"], form_b["form"], form_edge, "10%",
            ),
        },
        "form_analysis": {
            team_a.name: {"form": form_a["form"], "label": form_a["label"]},
            team_b.name: {"form": form_b["form"], "label": form_b["label"]},
        },
    }


# ── math helpers ──────────────────────────────────────────────────────────────

def _norm_edge(val_a: float, val_b: float) -> float:
    """Normalise two values to an edge in [-1, 1].

    Uses the larger absolute value as the scale so neither team can push
    the edge beyond ±1 regardless of how extreme the numbers are.
    """
    diff  = val_a - val_b
    scale = max(abs(val_a), abs(val_b), abs(diff), 1.0)
    return max(-1.0, min(1.0, diff / scale))


def _to_confidence(edge: float) -> int:
    """Map a [0, 1] dominance edge to a confidence percentage.

    50 (coin flip) → 92 (near-certain). Capped at 92 because football
    never offers a guaranteed outcome.
    """
    return min(92, max(55, int(50 + edge * 45)))


def _edge_block(name_a, name_b, val_a, val_b, edge, weight) -> dict:
    if edge > 0.05:
        advantage = name_a
    elif edge < -0.05:
        advantage = name_b
    else:
        advantage = "Even"
    return {"team_a": val_a, "team_b": val_b, "advantage": advantage, "weight": weight}


# ── narrative builder ─────────────────────────────────────────────────────────

def _build_reasoning(
    team_a, team_b, gd_a, gd_b,
    form_a, form_b,
    pts_edge, gd_edge, gf_edge, form_edge,
    predicted_winner,
) -> str:
    parts = []

    if predicted_winner == "Draw":
        parts.append(
            f"{team_a.name} and {team_b.name} are statistically inseparable. "
            f"Points, goal difference, goals scored and recent form all point to an "
            f"even contest — the model cannot split them with any confidence."
        )
        return " ".join(parts)

    loser_name  = team_b.name if predicted_winner == team_a.name else team_a.name
    winner_form = form_a      if predicted_winner == team_a.name else form_b
    loser_form  = form_b      if predicted_winner == team_a.name else form_a

    # Identify which metrics favour the winner
    def favours_winner(edge):
        return (edge > 0.05 and predicted_winner == team_a.name) or \
               (edge < -0.05 and predicted_winner == team_b.name)

    advantages = []
    if favours_winner(pts_edge):
        advantages.append("points tally")
    if favours_winner(gd_edge):
        advantages.append("goal difference")
    if favours_winner(gf_edge):
        advantages.append("goals scored")
    if favours_winner(form_edge):
        advantages.append("recent form")

    # Opening sentence
    if len(advantages) >= 3:
        adv_str = f"{', '.join(advantages[:-1])} and {advantages[-1]}"
        parts.append(
            f"The numbers strongly favour {predicted_winner}, who holds a clear statistical "
            f"advantage across {adv_str}."
        )
    elif len(advantages) == 2:
        parts.append(
            f"{predicted_winner} edges {loser_name} on {advantages[0]} and {advantages[1]}, "
            f"giving the model enough to make a clear call."
        )
    elif len(advantages) == 1:
        parts.append(
            f"A marginal statistical edge for {predicted_winner} on {advantages[0]} is enough "
            f"to tip this prediction — though {loser_name} will feel they can compete."
        )
    else:
        parts.append(
            f"{predicted_winner} comes out ahead on the weighted model despite the metrics "
            f"being closely contested across the board."
        )

    # Points context (highest weight)
    if abs(pts_edge) > 0.1:
        pts_leader = team_a if pts_edge > 0 else team_b
        pts_trailer = team_b if pts_edge > 0 else team_a
        parts.append(
            f"The points gap ({pts_leader.name} {pts_leader.points} vs "
            f"{pts_trailer.name} {pts_trailer.points}) carries the heaviest weight at 40% — "
            f"it is the most reliable proxy for consistent match quality."
        )

    # Goal difference context
    gd_fmt = lambda v: f"{'+' if v > 0 else ''}{v}"  # noqa: E731
    if abs(gd_edge) > 0.1:
        gd_leader = team_a if gd_edge > 0 else team_b
        gd_leader_val = gd_a if gd_edge > 0 else gd_b
        gd_trail_val  = gd_b if gd_edge > 0 else gd_a
        parts.append(
            f"Goal difference tells a similar story — {gd_leader.name}'s {gd_fmt(gd_leader_val)} "
            f"versus {(team_b if gd_edge > 0 else team_a).name}'s {gd_fmt(gd_trail_val)} "
            f"reflects both attacking output and defensive solidity (30% weight)."
        )

    # Form context (10% but adds colour)
    if abs(form_edge) > 0.15:
        parts.append(
            f"Form adds further nuance: {predicted_winner}'s recent run of "
            f"{winner_form['form']} ({winner_form['label'].lower()}) contrasts with "
            f"{loser_name}'s {loser_form['form']} ({loser_form['label'].lower()}), "
            f"suggesting a team carrying real momentum into this fixture."
        )
    elif abs(form_edge) > 0.05:
        parts.append(
            f"Recent form gives {predicted_winner} a small additional edge "
            f"({winner_form['form']} vs {loser_form['form']}) — not decisive, but worth noting."
        )
    else:
        parts.append(
            f"Form is essentially level between the two sides "
            f"({form_a['form']} vs {form_b['form']}), so it plays only a minimal role here."
        )

    return " ".join(parts)
