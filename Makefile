.PHONY: run migrate makemigrations shell superuser test sync

default: run

run:
	uv run python manage.py runserver

migrate:
	uv run python manage.py migrate

makemigrations:
	uv run python manage.py makemigrations

shell:
	uv run python manage.py shell

superuser:
	uv run python manage.py createsuperuser

test:
	uv run python manage.py test

sync:
	uv sync
