CREATE TABLE IF NOT EXISTS crypto_prices (
    id SERIAL PRIMARY KEY,
    symbol VARCHAR(20),
    name VARCHAR(100),
    price_usd NUMERIC,
    market_cap NUMERIC,
    volume_24h NUMERIC,
    price_change_24h NUMERIC,
    event_time TIMESTAMP,
    processed_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);