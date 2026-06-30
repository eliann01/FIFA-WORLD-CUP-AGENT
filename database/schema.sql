-- FIFA World Cup AI Agent — Database Schema
-- Tables will be defined here as features are added

-- Placeholder: teams table
CREATE TABLE IF NOT EXISTS teams (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    country_code TEXT NOT NULL,
    group_name TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Placeholder: matches table
CREATE TABLE IF NOT EXISTS matches (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    home_team_id INTEGER REFERENCES teams(id),
    away_team_id INTEGER REFERENCES teams(id),
    home_score INTEGER,
    away_score INTEGER,
    match_date TIMESTAMP,
    stage TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
