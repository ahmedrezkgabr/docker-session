import os
import socket
from contextlib import asynccontextmanager

import psycopg
import redis
from fastapi import FastAPI
from pydantic import BaseModel

# Hostnames "db" and "cache" are the service names in compose.yaml
DATABASE_URL = os.environ["DATABASE_URL"]
cache = redis.Redis(host=os.getenv("REDIS_HOST", "localhost"), port=6379, decode_responses=True)


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create the table on startup
    with psycopg.connect(DATABASE_URL) as conn:
        conn.execute(
            """
            CREATE TABLE IF NOT EXISTS notes (
                id SERIAL PRIMARY KEY,
                text TEXT NOT NULL,
                created_at TIMESTAMPTZ DEFAULT now()
            )
            """
        )
    yield


app = FastAPI(title="Notes API", lifespan=lifespan)


class NoteIn(BaseModel):
    text: str


@app.get("/")
def root():
    visits = cache.incr("visits")  # stored in Redis
    return {
        "message": "Hello from Docker Compose!",
        "visits": visits,
        "served_by": socket.gethostname(),
    }


@app.get("/notes")
def list_notes():
    with psycopg.connect(DATABASE_URL) as conn:
        rows = conn.execute("SELECT id, text, created_at FROM notes ORDER BY id").fetchall()
    return [{"id": r[0], "text": r[1], "created_at": r[2]} for r in rows]


@app.post("/notes", status_code=201)
def add_note(note: NoteIn):
    with psycopg.connect(DATABASE_URL) as conn:
        row = conn.execute(
            "INSERT INTO notes (text) VALUES (%s) RETURNING id, text, created_at", (note.text,)
        ).fetchone()
    return {"id": row[0], "text": row[1], "created_at": row[2]}


@app.get("/health")
def health():
    return {"status": "ok"}
