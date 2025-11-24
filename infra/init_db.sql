CREATE TABLE IF NOT EXISTS users (
  id SERIAL PRIMARY KEY,
  email TEXT UNIQUE NOT NULL,
  password_hash TEXT,
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS expenses (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id),
  date DATE NOT NULL,
  amount NUMERIC(12,2),
  currency VARCHAR(3) DEFAULT 'USD',
  category VARCHAR(64),
  merchant TEXT,
  note TEXT,
  created_at TIMESTAMP DEFAULT NOW()
);

CREATE TABLE IF NOT EXISTS forecasts (
  id SERIAL PRIMARY KEY,
  user_id INTEGER REFERENCES users(id),
  model TEXT,
  horizon_days INTEGER,
  generated_at TIMESTAMP DEFAULT NOW(),
  payload JSONB
);
