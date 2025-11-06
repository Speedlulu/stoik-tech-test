CREATE TABLE IF NOT EXISTS url (
    id UUID PRIMARY KEY DEFAULT uuidv4(),
    datetime_creation TIMESTAMP DEFAULT NOW(),
    shake256_digest BIGINT UNIQUE NOT NULL,
    original_url text NOT NULL
);
