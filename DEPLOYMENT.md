# Deployment checklist

1. Choose a Python hosting platform that supports Flask.
2. Set the start command to `gunicorn backend.app:app` (add Gunicorn to requirements for production).
3. Configure a persistent database path or migrate SQLite to managed PostgreSQL for multi-user production.
4. Set HTTPS and production environment variables.
5. Test admission and certificate APIs using non-real sample data.
6. Implement secure login separately before enabling student or official access.
7. Add backups, monitoring, rate limiting and privacy notice before public data collection.
