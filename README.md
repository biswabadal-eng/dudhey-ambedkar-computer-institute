# Dudhey Ambedkar Computer Institute

Website and starter backend for Dudhey Ambedkar Computer Institute.

## Technology
- HTML/CSS/JavaScript: website frontend
- Python + Flask: API backend
- SQLite: local development database

## Project layout
```text
dudhey-ambedkar-computer-institute/
├── frontend/       # Website pages, styles, scripts and gallery images
├── backend/        # Flask API and database initialization
├── assets/         # Additional assets
├── docs/           # Setup and deployment notes
├── .env.example
├── .gitignore
└── README.md
```

## Run locally
1. Install Python 3.10 or newer.
2. Create and activate a virtual environment.
3. Install dependencies:
   ```bash
   pip install -r backend/requirements.txt
   ```
4. Start the app from the repository root:
   ```bash
   python backend/app.py
   ```
5. Open http://127.0.0.1:5000

## API endpoints
- `GET /api/health` — service health check
- `POST /api/admissions` — validates and stores admission enquiries
- `POST /api/certificate-requests` — validates and stores certificate requests

The database is created at `backend/institute.db` on first run. It is ignored by Git.

## Important security and launch notes
- Student and official login screens are intentionally not enabled. Do not treat a front-end login form as authentication.
- Before collecting real student data publicly, deploy behind HTTPS, add rate limiting and CSRF/origin protections as appropriate, define a privacy/retention policy, restrict database access, and configure backups.
- Add proper staff/student authentication with hashed passwords, role-based authorization, password reset, audit logging and account provisioning before enabling dashboards.
- Verify institute address, contact details, course names, fees, certificate claims and admission rules before publishing.
- Do not commit real student records, passwords, API keys, `.env` files or database files.

## GitHub
Recommended: keep one `main` branch for the integrated application. Use feature branches for changes such as `feature/admissions`, `feature/student-portal`, and `feature/certificate-verification`, then merge through pull requests.
