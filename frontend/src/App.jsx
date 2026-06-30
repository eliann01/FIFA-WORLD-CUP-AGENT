import { BrowserRouter, Routes, Route } from 'react-router-dom'
import Navbar from './components/Navbar'
import HomePage from './pages/HomePage'
import StandingsPage from './pages/StandingsPage'
import MatchesPage from './pages/MatchesPage'

function App() {
  return (
    <BrowserRouter>
      <Navbar />
      <Routes>
        <Route path="/"          element={<HomePage />} />
        <Route path="/standings" element={<StandingsPage />} />
        <Route path="/matches"   element={<MatchesPage />} />
      </Routes>
    </BrowserRouter>
  )
}

export default App
