# Django Ninja Template

Django + django-ninja Template. 

Settings are read from environment variables using `pydantic-settings`.

## Requirements

- Python >= 3.14
- [uv](https://docs.astral.sh/uv/)

## Setup

```bash
uv sync
cp .env.example .env
uv run python manage.py migrate
uv run python manage.py runserver
```

- API Docs: {HOST}/api/docs
- home: {HOST}:8000/

## Makefile

| target | Description |
| --- | --- |
| `make run` | Run development server |
| `make migrate` / `make makemigrations` | Run migrations |
| `make shell` | Django shell |
| `make superuser` | Create superuser |
| `make test` | Run tests |
| `make sync` | `uv sync` |

## Structure

- `config/` — Project settings. `env.py` reads `.env` with pydantic-settings and passes it to `settings.py`
- `core/` — Main app
  - `api/router.py` — django-ninja `NinjaAPI` instance (connected to `api.urls` in `config/urls.py`)
  - `schemas/` — ninja `Schema` (pydantic models). `example.py` is a sample and can be deleted freely
  - `views/` — General Django views
  - `templates/core/` — Templates. `core/` subfolders use Django `APP_DIRS` namespace convention (prevents template name collisions across apps)

## Environment Variables

Refer to `.env.example`. Supports `SECRET_KEY`, `DEBUG`, `ALLOWED_HOSTS` (comma-separated, e.g. `localhost,127.0.0.1`).
