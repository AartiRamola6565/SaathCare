.PHONY: help init deps migrate run compose-up compose-down

help:
	@echo "Usage: make <target>"
	@echo "  init         Create virtualenv and install Python dependencies"
	@echo "  deps         Install Python dependencies"
	@echo "  migrate      Run Alembic migrations"
	@echo "  run          Start the app locally with Uvicorn"
	@echo "  compose-up   Start services with Docker Compose"
	@echo "  compose-down Stop Docker Compose services"

init:
	python -m venv .venv
	.venv/Scripts/pip install --upgrade pip
	.venv/Scripts/pip install -r requirements.txt

deps:
	python -m pip install --upgrade pip
	python -m pip install -r requirements.txt

migrate:
	.venv/Scripts/python -m alembic upgrade head

run:
	.venv/Scripts/python -m uvicorn app.main:app --reload

compose-up:
	docker compose up --build

compose-down:
	docker compose down
