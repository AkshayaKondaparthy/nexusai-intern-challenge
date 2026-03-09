
CREATE TABLE call_records (
    id SERIAL PRIMARY KEY,
    customer_phone VARCHAR(15) NOT NULL,
    channel VARCHAR(20) NOT NULL,
    transcript TEXT NOT NULL,
    ai_response TEXT NOT NULL,
    outcome VARCHAR(20) NOT NULL,
    confidence_score FLOAT CHECK (confidence_score BETWEEN 0 AND 1),
    csat_score INT CHECK (csat_score BETWEEN 1 AND 5),
    intent VARCHAR(100),
    timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    duration INT
);

CREATE INDEX idx_phone ON call_records(customer_phone);
CREATE INDEX idx_intent ON call_records(intent);
CREATE INDEX idx_timestamp ON call_records(timestamp);
