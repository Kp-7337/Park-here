# PARK HERE

**Find Your Slot. Book Your Space. Park Smart.**

PARK HERE is an independent commercial smart parking reservation, operator management, and platform administration web application built with Django REST Framework, PostgreSQL, and React + Vite + Tailwind CSS.

---

## Prerequisites

- **Python:** `3.14.7` (or `3.12+`)
- **Node.js:** `22.23.5` (Node 22 LTS) & **npm** `11.7.0`
- **PostgreSQL:** `17.x` with the `btree_gist` extension enabled on the `park_here` database
- **Git:** `2.40+`

---

## Environment Setup

1. Copy `.env.example` to `.env` in the repository root and fill in your local PostgreSQL password and keys (never commit `.env`):
   - **Windows (PowerShell):**
     ```powershell
     Copy-Item .env.example .env
     ```
   - **Linux / macOS:**
     ```bash
     cp .env.example .env
     ```

2. Create the PostgreSQL database and enable `btree_gist`:
   ```sql
   CREATE DATABASE park_here;
   \c park_here
   CREATE EXTENSION IF NOT EXISTS btree_gist;
   ```

---

## Backend Setup & Run (Django + DRF, Port `8000`)

### Windows (PowerShell)
```powershell
cd backend
C:\Users\Asus\AppData\Local\Programs\Python\Python314\python.exe -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8000
```

### Linux / macOS
```bash
cd backend
python3.14 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver 8000
```

OpenAPI documentation:
- Schema: `http://localhost:8000/api/schema/`
- Swagger UI: `http://localhost:8000/api/docs/`

---

## Frontend Setup & Run (React + TypeScript + Vite + Tailwind CSS, Port `4200`)

### Windows / Linux / macOS
```bash
cd frontend
npm install
npm run dev
```

Application URL: `http://localhost:4200`

### Vercel Deployment Notes (Frontend)
- Configuration file: `frontend/vercel.json` (Vite framework, `npm run build`, output directory `dist`, SPA fallback rewrite for React Router).
- Set Vercel Project **Root Directory** to `frontend` and configure `VITE_API_BASE_URL` to your deployed backend API URL (never store backend secrets in `VITE_*` variables).

---

## Running Tests & Linters

### Backend
```bash
cd backend
pytest
ruff check .
```

### Frontend
```bash
cd frontend
npm run typecheck
npm run lint
npm run format:check
npm test
npm run build
```
