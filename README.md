# ChangeRadar

ChangeRadar is a project for identifying and communicating meaningful changes across connected workspaces and services.

## Project structure

- `backend/` - API and server-side application
- `frontend/` - User-facing application
- `docs/` - Product and engineering documentation
- `atlassian/` - Atlassian integrations and configuration

See [docs/PRD.md](docs/PRD.md) for the initial product requirements draft.

## Backend

From the repository root, create the Python environment and install backend dependencies:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

Run the API and tests from the `backend` directory:

```powershell
cd backend
..\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
..\.venv\Scripts\python.exe -m pytest
```

The health endpoint is available at `http://127.0.0.1:8000/health`, with interactive API
documentation at `http://127.0.0.1:8000/docs`.
