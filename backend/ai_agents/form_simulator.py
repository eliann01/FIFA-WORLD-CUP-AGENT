"""Deterministic form simulator.

Derives a plausible last-3-match W/D/L string from a team's current
statistics.  Uses the team's id as a secondary variation factor so
teams with identical stats still receive slightly different patterns
(e.g. W,W,D vs W,D,W).  Output is fully deterministic — the same
team always produces the same form string.
"""


def simulate_form(team) -> dict:
    """Return simulated recent form based on current team statistics.

    form_score is a weighted composite clamped to [-5, 10]:
      - points contribute most   (reflect actual results)
      - goal difference rewards  attacking+defensive balance
      - goals for adds flair     (attacking output)

    Returns a dict with:
      form    — 3-char string, e.g. "WDW"
      label   — human-readable form description
      wins / draws / losses — counts
      numeric — 0.0–1.0 for use as a predictor input
    """
    gd          = team.goals_for - team.goals_against
    form_score  = (team.points * 1.5) + (gd * 0.8) + (team.goals_for * 0.3)
    form_score  = max(-5.0, min(10.0, form_score))
    alt         = team.id % 2  # 0 or 1 — differentiates equal-score teams

    if form_score >= 8.0:
        results = ["W", "W", "W"]
    elif form_score >= 6.0:
        results = ["W", "W", "D"] if alt == 0 else ["W", "D", "W"]
    elif form_score >= 3.5:
        results = ["W", "D", "L"] if alt == 0 else ["D", "W", "D"]
    elif form_score >= 1.5:
        results = ["D", "D", "L"] if alt == 0 else ["D", "L", "D"]
    elif form_score >= -0.5:
        results = ["L", "D", "L"] if alt == 0 else ["D", "L", "L"]
    else:
        results = ["L", "L", "D"] if alt == 0 else ["L", "L", "L"]

    wins   = results.count("W")
    draws  = results.count("D")
    losses = results.count("L")
    form_pts = wins * 3 + draws  # 0–9

    if form_pts >= 8:
        label = "Excellent — on fire right now"
    elif form_pts >= 6:
        label = "Strong — two wins from three"
    elif form_pts >= 4:
        label = "Decent — trending upward"
    elif form_pts >= 2:
        label = "Inconsistent — form a concern"
    elif form_pts == 1:
        label = "Struggling — winless run"
    else:
        label = "Poor — deep in a crisis"

    return {
        "form":    "".join(results),
        "label":   label,
        "wins":    wins,
        "draws":   draws,
        "losses":  losses,
        "numeric": form_pts / 9.0,  # 0.0 → 1.0
    }
