.PHONY: up down build env logs migrate shell

up:
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml up -d

down:
	docker-compose down

build:
	docker-compose -f docker-compose.yml -f docker-compose.dev.yml build

env:
	cp .env.example .env

logs:
	docker-compose logs -f

migrate:
	docker-compose exec gateway alembic upgrade head

shell:
	docker-compose exec gateway bash
