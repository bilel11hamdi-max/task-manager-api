# Task Manager REST API

A containerized Task Manager REST API built with Python 3, Flask, and SQLite, tested with Pytest, and automated with GitHub Actions CI.

![CI Pipeline](https://github.com/bilel11hamdi-max/task-manager-api/actions/workflows/ci.yml/badge.svg)

## Features
- CRUD endpoints on /tasks/ (GET, POST, PUT, DELETE)
- Input validation and JSON error handling
- Automated Pytest suite with isolated SQLite DBs
- Docker image (python:3.12-slim) with volume persistence
- GitHub Actions CI running pytest and docker build

## Run Locally
1. Create and activate venv: python -m venv venv ; .\venv\Scripts\Activate.ps1
2. Install dependencies: pip install -r requirements.txt
3. Run API: python run.py

## Run with Docker
- Build: docker build -t task-manager-api:latest .
- Run: docker run -d --name task-manager-api -p 5000:5000 -v ${PWD}\data:/app/instance task-manager-api:latest

## Run Tests
- python -m pytest -v
