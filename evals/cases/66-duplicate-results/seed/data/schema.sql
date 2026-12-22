CREATE TABLE records (
    id INTEGER PRIMARY KEY,
    name TEXT NOT NULL
);
CREATE TABLE details (
    id INTEGER PRIMARY KEY,
    record_id INTEGER NOT NULL REFERENCES records (id),
    status TEXT NOT NULL
);
