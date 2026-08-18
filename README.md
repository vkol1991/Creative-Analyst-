# Creative-Analyst - MVP scaffold

This repository contains a minimal scaffold for a live dashboard to collect and present digital advertising creatives from public transport platforms (redBus, FreshBus, IntrCity, AbhiBus, etc.).

What's included in this branch:
- docker-compose for local development (Postgres, Redis, MinIO, backend, frontend)
- a small FastAPI backend skeleton (backend/app) with DB models for creatives
- a minimal React frontend skeleton (frontend/src) to show a gallery placeholder

How to run locally (development)
1. Ensure Docker and docker-compose are installed.
2. From the repo root, run:

   docker-compose up --build

3. Backend will be available at http://localhost:8000
   Frontend will be available at http://localhost:3000

Next recommended steps (I'll implement on request):
- Add Playwright-based scrapers for target transport sites and social channels
- Add ingestion worker (Celery + Redis) and media processing (thumbnail, OCR)
- Add DB migrations (Alembic), authentication, and CI
- Wire frontend to backend API and add live updates via SSE or WebSocket

If you'd like, I can start adding the first scraper (redBus) and an end-to-end example next.
