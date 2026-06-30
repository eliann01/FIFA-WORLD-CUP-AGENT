import { Link, NavLink } from 'react-router-dom'

function Navbar() {
  return (
    <nav className="navbar">
      <Link to="/" className="navbar-brand">
        FIFA <span>World Cup</span>
      </Link>
      <div className="navbar-links">
        <NavLink to="/" end>Home</NavLink>
        <NavLink to="/standings">Standings</NavLink>
        <NavLink to="/matches">Matches</NavLink>
      </div>
    </nav>
  )
}

export default Navbar
