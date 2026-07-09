/*
Project JARVIS

Atlas Schema v1
*/

CREATE TABLE IF NOT EXISTS projects (

    id SERIAL PRIMARY KEY,

    name TEXT NOT NULL,

    description TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

CREATE TABLE IF NOT EXISTS knowledge (

    id SERIAL PRIMARY KEY,

    category TEXT,

    key TEXT,

    value TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);

CREATE TABLE IF NOT EXISTS decisions (

    id SERIAL PRIMARY KEY,

    title TEXT,

    rationale TEXT,

    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP

);