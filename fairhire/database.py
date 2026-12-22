import sqlite3
import json
from pathlib import Path

DB_PATH = Path(__file__).resolve().parent.parent / "fairhire.db"

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                required_skills TEXT NOT NULL,
                min_experience REAL NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS candidates (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                candidate_code TEXT NOT NULL,
                job_id INTEGER NOT NULL,
                original_filename TEXT NOT NULL,
                candidate_name TEXT,
                candidate_email TEXT,
                profile_json TEXT NOT NULL,
                score REAL NOT NULL,
                explanation_json TEXT NOT NULL,
                fairness_json TEXT,
                status TEXT DEFAULT 'Reviewed',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY(job_id) REFERENCES jobs(id)
            )
        """)
        conn.execute("""
            CREATE TABLE IF NOT EXISTS interviews (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                candidate_id INTEGER NOT NULL,
                proposed_slot TEXT NOT NULL,
                approved INTEGER DEFAULT 0,
                email_sent INTEGER DEFAULT 0,
                FOREIGN KEY(candidate_id) REFERENCES candidates(id)
            )
        """)

def save_job(title, description, skills, min_experience):
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO jobs(title, description, required_skills, min_experience) VALUES(?,?,?,?)",
            (title, description, json.dumps(skills), min_experience)
        )
        return cur.lastrowid

def get_jobs():
    with get_connection() as conn:
        return conn.execute("SELECT * FROM jobs ORDER BY id DESC").fetchall()

def save_candidate(data):
    with get_connection() as conn:
        cur = conn.execute("""
            INSERT INTO candidates(
                candidate_code, job_id, original_filename, candidate_name,
                candidate_email, profile_json, score, explanation_json, fairness_json
            ) VALUES(?,?,?,?,?,?,?,?,?)
        """, (
            data["candidate_code"], data["job_id"], data["original_filename"],
            data.get("candidate_name", ""), data.get("candidate_email", ""),
            json.dumps(data["profile"]), data["score"],
            json.dumps(data["explanation"]), json.dumps(data.get("fairness", {}))
        ))
        return cur.lastrowid

def get_candidates(job_id=None):
    with get_connection() as conn:
        if job_id:
            return conn.execute(
                "SELECT * FROM candidates WHERE job_id=? ORDER BY score DESC", (job_id,)
            ).fetchall()
        return conn.execute("SELECT * FROM candidates ORDER BY id DESC").fetchall()

def get_candidate(candidate_id):
    with get_connection() as conn:
        return conn.execute("SELECT * FROM candidates WHERE id=?", (candidate_id,)).fetchone()

def save_interview(candidate_id, slot):
    with get_connection() as conn:
        cur = conn.execute(
            "INSERT INTO interviews(candidate_id, proposed_slot) VALUES(?,?)",
            (candidate_id, slot)
        )
        return cur.lastrowid

def get_interviews():
    with get_connection() as conn:
        return conn.execute("""
            SELECT i.*, c.candidate_code, c.candidate_name, c.candidate_email,
                   j.title AS job_title
            FROM interviews i
            JOIN candidates c ON c.id=i.candidate_id
            JOIN jobs j ON j.id=c.job_id
            ORDER BY i.id DESC
        """).fetchall()

def approve_interview(interview_id):
    with get_connection() as conn:
        conn.execute("UPDATE interviews SET approved=1 WHERE id=?", (interview_id,))

def mark_email_sent(interview_id):
    with get_connection() as conn:
        conn.execute("UPDATE interviews SET email_sent=1 WHERE id=?", (interview_id,))

def delete_candidate(candidate_id):
    """Delete a candidate and their related interview records."""
    with get_connection() as conn:

        # Delete related interview records first
        conn.execute(
            "DELETE FROM interviews WHERE candidate_id = ?",
            (candidate_id,)
        )

        # Delete candidate record
        cursor = conn.execute(
            "DELETE FROM candidates WHERE id = ?",
            (candidate_id,)
        )

        return cursor.rowcount > 0