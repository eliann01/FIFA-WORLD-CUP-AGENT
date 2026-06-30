import { useState, useEffect } from 'react'
import StatusMessage from '../components/StatusMessage'
import StandingsTable from '../components/StandingsTable'
import { getStandings } from '../services/api'

function StandingsPage() {
  const [standings, setStandings] = useState(null)
  const [loading, setLoading]     = useState(true)
  const [error, setError]         = useState(false)

  useEffect(() => {
    getStandings()
      .then(data => setStandings(data))
      .catch(() => setError(true))
      .finally(() => setLoading(false))
  }, [])

  const groups = standings ? Object.entries(standings) : []

  return (
    <div className="page">
      <h1 className="page-title">Standings</h1>

      <StatusMessage
        loading={loading}
        error={error}
        empty={!loading && !error && groups.length === 0}
        loadingText="Loading standings..."
        errorText="Failed to load standings. Is the backend running?"
        emptyText="No standings data available yet."
      />

      {groups.map(([group, teams]) => (
        <StandingsTable key={group} group={group} teams={teams} />
      ))}
    </div>
  )
}

export default StandingsPage
