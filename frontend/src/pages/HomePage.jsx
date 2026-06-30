import { Link } from 'react-router-dom'

function HomePage() {
  return (
    <div className="page">
      <div className="home-hero">
        <h1>FIFA <span>World Cup</span> AI Agent</h1>
        <p>Live standings, match results, and AI-powered insights</p>
      </div>

      <div className="home-cards">
        <Link to="/standings" className="home-card">
          <div className="home-card-icon">🏆</div>
          <h2>Standings</h2>
          <p>Group table ranked by points, goal difference, and goals scored</p>
        </Link>

        <Link to="/matches" className="home-card">
          <div className="home-card-icon">⚽</div>
          <h2>Matches</h2>
          <p>All fixtures, scores, and match stages</p>
        </Link>
      </div>
    </div>
  )
}

export default HomePage
