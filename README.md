# ChangeRadar

**Know what your code change could affect before it ships.**

ChangeRadar is a planned Bitbucket pull-request impact-analysis app for Python repositories. It aims to help developers and reviewers see which files may be affected by a change, why they are connected, and which tests may deserve attention.

## The idea

A pull request shows the files that changed, but not always the wider dependency chain. ChangeRadar will retrieve a PR's changed files, parse Python imports with the standard-library AST (without executing repository code), resolve internal imports, and build a directed dependency graph. It will then trace direct and transitive dependents and show the paths and evidence behind each finding.

The deterministic analysis is the source of truth. An optional LLM may explain those findings in plain language, but it will not discover dependencies or change the risk score. Missing information and static-analysis limitations will be visible rather than hidden.

For example, if `payment.py` imports `auth.py` and `checkout.py` imports `payment.py`, a change to `auth.py` may affect `payment.py` directly and `checkout.py` transitively. This is an illustrative scenario, not a measured result.

## Planned technology

| Area | Technology | Status |
|---|---|---|
| Backend API | Python, FastAPI, Pydantic, Pydantic Settings, HTTPX | Initial FastAPI scaffold and first-pass schemas exist. |
| Static analysis | Python `ast`, `pathlib` | Planned; analyzed source will not be executed. |
| Dependency graph | NetworkX | Planned. |
| Web UI | React, TypeScript, Vite, Tailwind CSS, shadcn/ui, React Flow | Planned; `frontend/` is currently a placeholder. |
| Atlassian app | Forge Custom UI integrated with Bitbucket Cloud | Required for the target Codegeist workflow; not implemented yet. |
| AI explanation | Provider-independent adapter; OpenAI or Gemini are candidates | Optional and not selected; deterministic fallback is planned. |
| Results storage | In-memory for the MVP; SQLite is a later option | Planned; persistence behavior is not implemented. |

Hosting providers and the LLM provider are not finalized. See [the architecture](docs/ARCHITECTURE.md) for proposed components, security boundaries, and open decisions.

## Current status

This repository is at the early scaffold stage. It currently includes a FastAPI application, `GET /health`, initial Pydantic schemas, and tests for the health route and schema validation. Bitbucket retrieval, Forge integration, dependency analysis, risk scoring, the dashboard, and deployment remain planned work.

## Atlassian Codegeist 2026

ChangeRadar is being developed for **Atlassian Codegeist 2026** in the **Apps for Software Teams** category. The planned experience uses Forge as the in-product entry point to analyze Bitbucket pull requests; Forge is part of the workflow, not a separate demo integration.

| Milestone | Date |
|---|---|
| Registration/submission period begins | October 27, 2026 |
| Internal MVP target | December 19, 2026 |
| Internal submission target | December 20–21, 2026 |
| Competition submission deadline | December 22, 2026, 12:00 PM PST (8:00 PM UTC) / December 23, 2026, 1:30 AM IST |
| Prize pool in the project planning brief | $120,000 |

Marketplace publication and bonus integrations (Rovo, Atlassian MCP, and Teamwork Graph) are stretch goals, not MVP requirements. Dates and eligibility are planning details; check the [official Codegeist rules](https://codegeist2026.devpost.com/rules) and [event page](https://codegeist2026.devpost.com/) before submitting.

More detail:

- [Product requirements](docs/PRD.md)
- [Architecture](docs/ARCHITECTURE.md)
- [Decision log and submission checklist](docs/decision-log.md)

## Run the backend scaffold

From the repository root, create a virtual environment and install backend dependencies:

```powershell
py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r backend\requirements.txt
```

Start the API and run its tests from the `backend` directory:

```powershell
cd backend
..\.venv\Scripts\python.exe -m uvicorn app.main:app --reload
```

In another terminal:

```powershell
cd backend
..\.venv\Scripts\python.exe -m pytest
```

When the server is running:

- Health check: <http://127.0.0.1:8000/health>
- Interactive API docs: <http://127.0.0.1:8000/docs>

## Repository layout

- `backend/` — Python API and tests.
- `frontend/` — planned React dashboard.
- `atlassian/` — planned Forge app and integration configuration.
- `docs/` — product requirements, decisions, and architecture.
