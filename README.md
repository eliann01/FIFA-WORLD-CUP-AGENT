# FIFA World Cup AI Agent

An AI-powered dashboard for FIFA World Cup standings, match results, and intelligent match analysis — built with FastAPI and React.

---

## Features

- **Group Standings** — live table ranked by points, goal difference, and goals scored (FIFA tiebreaker rules)
- **Match Tracking** — create fixtures, record scores, and watch team stats update automatically
- **AI Match Summaries** — ESPN-style natural-language commentary generated for every played match
- **AI Predictions** — weighted statistical model (points 40%, GD 30%, goals 20%, form 10%) with confidence scores and full reasoning

---

## Tech Stack

| Layer    | Technology                              |
|----------|-----------------------------------------|
| Backend  | FastAPI + Python 3.11+                  |
| Database | SQLite via SQLAlchemy ORM               |
| Frontend | React 18 + Vite                         |
| AI       | Rule-based engine — no external APIs    |

---

## Project Structure

```
fifa-world-cup-agent/
├── backend/
│   ├── ai_agents/          # Match summarizer, predictor, form simulator
│   ├── database/           # SQLAlchemy connection, seed data
│   ├── models/             # ORM models + Pydantic schemas
│   ├── routes/             # FastAPI routers (teams, matches, standings, ai)
│   ├── services/           # Business logic layer
│   ├── utils/              # Shared helpers (response envelope)
│   ├── main.py             # App entry point, exception handlers
│   └── requirements.txt
├── frontend/
│   ├── src/
│   │   ├── components/     # Navbar, StandingsTable, MatchCard, StatusMessage
│   │   ├── pages/          # HomePage, StandingsPage, MatchesPage
│   │   ├── services/       # Axios API client
│   │   └── styles/         # Global CSS
│   ├── index.html
│   └── package.json
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.11+
- Node.js 18+

### Backend

```bash
cd backend

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp .env.example .env

# Start the server (auto-creates DB and seeds test data)
uvicorn main:app --reload
```

API runs at **http://localhost:8000**  
Interactive docs at **http://localhost:8000/docs**

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Dashboard runs at **http://localhost:5173**

---

## API Reference

All endpoints return a consistent envelope:

```json
{
  "success": true,
  "data": "...",
  "message": "Human-readable status"
}
```

### Health

| Method | Endpoint  | Description        |
|--------|-----------|--------------------|
| GET    | `/health` | Server health check|

### Teams

| Method | Endpoint   | Description         |
|--------|------------|---------------------|
| GET    | `/teams/`  | List all teams      |
| POST   | `/teams/`  | Add a new team      |

**POST /teams/ body:**
```json
{ "name": "Brazil", "group": "A" }
```

### Matches

| Method | Endpoint                     | Description             |
|--------|------------------------------|-------------------------|
| GET    | `/matches/`                  | List all matches        |
| POST   | `/matches/`                  | Create a fixture        |
| PUT    | `/matches/{id}/result`       | Record or update score  |

**POST /matches/ body:**
```json
{ "team_a_id": 1, "team_b_id": 2, "stage": "group" }
```

**PUT /matches/{id}/result body:**
```json
{ "score_a": 2, "score_b": 1 }
```

### Standings

| Method | Endpoint       | Description                              |
|--------|----------------|------------------------------------------|
| GET    | `/standings/`  | Group table ranked by FIFA tiebreakers   |

### AI

| Method | Endpoint                             | Description                         |
|--------|--------------------------------------|-------------------------------------|
| GET    | `/ai/match-summary/{id}`             | ESPN-style match commentary         |
| GET    | `/ai/predict/{team_a_id}/{team_b_id}`| Statistical prediction + reasoning  |

**Prediction response includes:**
- `predicted_winner` — team name or "Draw"
- `confidence` — 50–92%
- `reasoning` — plain-English analyst explanation
- `breakdown` — per-metric breakdown with weights
- `form_analysis` — last-3-match form for each team

---

## Screenshots

> _Add screenshots here after running the app._

| Dashboard | Standings | Matches |
|-----------|-----------|---------|
| _(coming soon)_ | _(coming soon)_ | _(coming soon)_ |

---

## Seed Data

On first startup the server automatically seeds:

- 4 teams in Group A: Brazil, Germany, Argentina, France
- 2 played matches: Brazil 2–0 Germany · Argentina 1–1 France

This gives the standings and AI endpoints real data to work with immediately.

---

## License

MIT
