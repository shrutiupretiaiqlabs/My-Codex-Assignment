# Repository Guidelines

## Project Structure & Module Organization

CodexLab is a compact FastAPI task-tracker API. Keep HTTP routing in `app/main.py`, request and response models in `app/schemas.py`, business rules in `app/service.py`, and JSON persistence helpers in `app/store.py`. Sample/runtime task data lives in `data/tasks.json`. There is no frontend, template, or asset directory: FastAPI generates the API documentation at `/docs`.

Do not casually change `data/tasks.json`; API exercises can modify it at runtime. Restore test-only data changes before submitting a code change unless data updates are intentional.

## Build, Test, and Development Commands

Create and use the local virtual environment (PowerShell):

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
uvicorn app.main:app --reload
```

The server listens on `http://127.0.0.1:8000`; use `/docs` for Swagger UI and `/health` for a quick availability check. Test endpoints manually with `curl`, for example `curl "http://127.0.0.1:8000/tasks?status=open"`.

## Coding Style & Naming Conventions

Use Python with four-space indentation, type hints, and concise docstrings for service/store functions. Follow existing names: `snake_case` for functions and variables, `PascalCase` for Pydantic models and enums, and singular model names such as `TaskCreate`. Keep route handlers thin; put persistence and filtering behavior in the service or store layers. No formatter or linter is configured, so match the surrounding code and keep imports grouped and minimal.

## Testing Guidelines

No automated test suite or coverage target is currently committed. When adding behavior, add `pytest` tests under `tests/` using names such as `test_list_tasks_filters_by_status`. Cover successful behavior, validation failures, and 404 responses. Until then, verify changes against the running server with `/health`, `GET /tasks`, a create request, and a completion request. Preserve the lab's intentional starter defects unless the task explicitly asks to fix them.

## Commit & Pull Request Guidelines

Recent history uses short, imperative summaries, sometimes with a scope prefix: `docs: align prerequisites` or `Add task tracker lab`. Keep commits focused. In a pull request, describe the user-visible behavior, list verification commands, link the relevant issue or lab task when available, and call out any deliberate changes to `data/tasks.json`. Screenshots are unnecessary for API-only changes; include request/response examples instead.
