import { useState, useEffect } from 'react'
import StatusMessage from '../components/StatusMessage'
import MatchCard from '../components/MatchCard'
import { getMatches } from '../services/api'

function MatchesPage() {
  const [matches, setMatches] = useState([])
  const [loading, setLoading] = useState(true)
  const [error, setError]     = useState(false)

  useEffect(() => {
    getMatches()
      .then(data => setMatches(data))
      .catch(() => setError(true))
      .finally(() => setLoading(false))
  }, [])

  return (
    <div className="page">
      <h1 className="page-title">Matches</h1>

      <StatusMessage
        loading={loading}
        error={error}
        empty={!loading && !error && matches.length === 0}
        loadingText="Loading matches..."
        errorText="Failed to load matches. Is the backend running?"
        emptyText="No matches scheduled yet."
      />

      {matches.length > 0 && (
        <div className="card">
          <div className="match-list">
            {matches.map(match => (
              <MatchCard key={match.id} match={match} />
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

export default MatchesPage
