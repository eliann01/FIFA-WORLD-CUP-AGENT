function MatchCard({ match }) {
  const { team_a, team_b, score_a, score_b, stage, played } = match

  return (
    <div className="match-card">
      <div className="match-team match-team-a">{team_a.name}</div>

      <div className="match-score">
        {played
          ? <span className="score-value">{score_a} – {score_b}</span>
          : <span className="score-placeholder">vs</span>
        }
        <span className="stage-badge">{stage}</span>
      </div>

      <div className="match-team match-team-b">{team_b.name}</div>
    </div>
  )
}

export default MatchCard
