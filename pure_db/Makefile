.PHONY: up down run migrate

up:
	docker-compose up -d

down:
	docker-compose down

run:
	poetry run python __main__.py

migrate:
	alembic upgrade head
