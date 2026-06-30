# FIFA World Cup AI Agent

An AI-powered agent for FIFA World Cup data, predictions, and insights.

## Tech Stack

- **Backend**: FastAPI (Python)
- **Frontend**: React + Vite
- **Database**: SQLite via SQLAlchemy
- **AI**: Anthropic Claude

## Project Structure

```
fifa-world-cup-agent/
├── backend/
│   ├── ai_agents/       # AI agent logic (Claude integrations)
│   ├── api_routes/      # FastAPI route handlers
│   ├── main.py          # FastAPI app entry point
│   ├── requirements.txt # Python dependencies
│   └── .env.example     # Environment variable template
├── database/
│   └── schema.sql       # SQLite schema definitions
├── frontend/
│   ├── public/          # Static assets
│   ├── src/
│   │   ├── App.jsx      # Root React component
│   │   └── main.jsx     # React entry point
│   ├── index.html
│   ├── package.json
│   └── vite.config.js   # Vite + dev proxy config
├── .gitignore
└── README.md
```

## Getting Started

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env   # fill in your API key
uvicorn main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

API runs on `http://localhost:8000`, frontend on `http://localhost:5173`.
