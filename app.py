import os
import re
import sqlite3
import secrets
from datetime import datetime, timezone
from pathlib import Path
from flask import Flask, jsonify, request, send_from_directory

ROOT = Path(__file__).resolve().parent.parent
FRONTEND = ROOT / "frontend"
DB_PATH = Path(os.environ.get("DATABASE_PATH", ROOT / "backend" / "institute.db"))

app = Flask(__name__, static_folder=None)
app.config["MAX_CONTENT_LENGTH"] = 1 * 1024 * 1024

def connect_db():
    DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with connect_db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS admissions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            reference TEXT UNIQUE NOT NULL,
            student_name TEXT NOT NULL,
            dob TEXT NOT NULL,
            guardian TEXT NOT NULL,
            phone TEXT NOT NULL,
            email TEXT,
            gender TEXT,
            course TEXT NOT NULL,
            education TEXT,
            address TEXT NOT NULL,
            created_at TEXT NOT NULL
        )""")
        con.execute("""CREATE TABLE IF NOT EXISTS certificate_requests (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            reference TEXT UNIQUE NOT NULL,
            student_name TEXT NOT NULL,
            student_id TEXT NOT NULL,
            certificate_type TEXT NOT NULL,
            phone TEXT NOT NULL,
            created_at TEXT NOT NULL
        )""")

def clean(value, limit=300):
    return str(value or "").strip()[:limit]

def valid_phone(value):
    return bool(re.fullmatch(r"[0-9+()\- ]{7,20}", value or ""))

@app.get("/")
def home():
    return send_from_directory(FRONTEND, "index.html")

@app.get("/<path:path>")
def static_files(path):
    # Prevent directory traversal and serve only files inside frontend.
    return send_from_directory(FRONTEND, path)

@app.get("/api/health")
def health():
    return jsonify(status="ok", service="Dudhey Ambedkar Computer Institute API")

@app.post("/api/admissions")
def create_admission():
    data = request.get_json(silent=True) or {}
    fields = {
        "student_name": clean(data.get("student_name"), 120),
        "dob": clean(data.get("dob"), 20),
        "guardian": clean(data.get("guardian"), 120),
        "phone": clean(data.get("phone"), 20),
        "email": clean(data.get("email"), 160),
        "gender": clean(data.get("gender"), 40),
        "course": clean(data.get("course"), 120),
        "education": clean(data.get("education"), 120),
        "address": clean(data.get("address"), 600),
    }
    for key in ("student_name", "dob", "guardian", "phone", "course", "address"):
        if not fields[key]:
            return jsonify(error=f"{key.replace('_', ' ').title()} is required."), 400
    if not valid_phone(fields["phone"]):
        return jsonify(error="Please enter a valid phone number."), 400
    if fields["email"] and not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", fields["email"]):
        return jsonify(error="Please enter a valid email address."), 400

    reference = "DAI-ADM-" + secrets.token_hex(3).upper()
    created = datetime.now(timezone.utc).isoformat()
    with connect_db() as con:
        con.execute("""INSERT INTO admissions
            (reference, student_name, dob, guardian, phone, email, gender, course, education, address, created_at)
            VALUES (:reference, :student_name, :dob, :guardian, :phone, :email, :gender, :course, :education, :address, :created_at)""",
            {**fields, "reference": reference, "created_at": created})
    return jsonify(message="Admission enquiry received successfully.", reference=reference), 201

@app.post("/api/certificate-requests")
def create_certificate_request():
    data = request.get_json(silent=True) or {}
    fields = {
        "student_name": clean(data.get("student_name"), 120),
        "student_id": clean(data.get("student_id"), 80),
        "certificate_type": clean(data.get("certificate_type"), 100),
        "phone": clean(data.get("phone"), 20),
    }
    if not all(fields.values()):
        return jsonify(error="Please complete all required certificate request fields."), 400
    if not valid_phone(fields["phone"]):
        return jsonify(error="Please enter a valid phone number."), 400
    reference = "DAI-CERT-" + secrets.token_hex(3).upper()
    created = datetime.now(timezone.utc).isoformat()
    with connect_db() as con:
        con.execute("""INSERT INTO certificate_requests
            (reference, student_name, student_id, certificate_type, phone, created_at)
            VALUES (:reference, :student_name, :student_id, :certificate_type, :phone, :created_at)""",
            {**fields, "reference": reference, "created_at": created})
    return jsonify(message="Certificate request received successfully.", reference=reference), 201

if __name__ == "__main__":
    init_db()
    app.run(host="127.0.0.1", port=int(os.environ.get("PORT", "5000")), debug=False)
