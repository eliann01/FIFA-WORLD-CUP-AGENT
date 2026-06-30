function GD({ value }) {
  const cls = value > 0 ? 'gd-pos' : value < 0 ? 'gd-neg' : 'gd-zero'
  return <span className={cls}>{value > 0 ? `+${value}` : value}</span>
}

function StandingsTable({ group, teams }) {
  return (
    <div className="card">
      <div className="card-header">
        <span className="card-header-label">Group {group}</span>
      </div>
      <table className="standings-table">
        <thead>
          <tr>
            <th>#</th>
            <th>Team</th>
            <th className="num">Pts</th>
            <th className="num">GF</th>
            <th className="num">GA</th>
            <th className="num">GD</th>
          </tr>
        </thead>
        <tbody>
          {teams.map(team => (
            <tr key={team.id}>
              <td className="rank-cell num">{team.rank}</td>
              <td className="team-name-cell">{team.name}</td>
              <td className="pts-cell num">{team.points}</td>
              <td className="num">{team.goals_for}</td>
              <td className="num">{team.goals_against}</td>
              <td className="num"><GD value={team.goal_difference} /></td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  )
}

export default StandingsTable
