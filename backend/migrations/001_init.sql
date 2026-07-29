CREATE TABLE IF NOT EXISTS treasury_signals (
    id SERIAL PRIMARY KEY,
    as_of_date DATE NOT NULL,
    cash_in DOUBLE PRECISION NOT NULL,
    cash_out DOUBLE PRECISION NOT NULL,
    balance DOUBLE PRECISION NOT NULL
);

CREATE TABLE IF NOT EXISTS forecast_runs (
    id SERIAL PRIMARY KEY,
    horizon_days INTEGER NOT NULL,
    model_version VARCHAR(100) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS forecast_points (
    id SERIAL PRIMARY KEY,
    run_id INTEGER NOT NULL REFERENCES forecast_runs(id),
    as_of_date DATE NOT NULL,
    predicted_balance DOUBLE PRECISION NOT NULL,
    lower_bound DOUBLE PRECISION NOT NULL,
    upper_bound DOUBLE PRECISION NOT NULL
);

CREATE TABLE IF NOT EXISTS stress_scenario_runs (
    id SERIAL PRIMARY KEY,
    scenario_name VARCHAR(100) NOT NULL,
    severity VARCHAR(20) NOT NULL,
    shock_percent DOUBLE PRECISION NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE TABLE IF NOT EXISTS stress_scenario_points (
    id SERIAL PRIMARY KEY,
    run_id INTEGER NOT NULL REFERENCES stress_scenario_runs(id),
    as_of_date DATE NOT NULL,
    baseline_balance DOUBLE PRECISION NOT NULL,
    stressed_balance DOUBLE PRECISION NOT NULL
);

CREATE TABLE IF NOT EXISTS anomaly_events (
    id SERIAL PRIMARY KEY,
    signal_id INTEGER REFERENCES treasury_signals(id),
    score DOUBLE PRECISION NOT NULL,
    severity VARCHAR(20) NOT NULL,
    reason VARCHAR(255) NOT NULL,
    created_at TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP
);
