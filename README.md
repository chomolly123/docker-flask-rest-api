cat << 'EOF' > README.md
# Containerized Python Flask REST API

A lightweight, production-structured REST API built with Python Flask and packaged using Docker. This project demonstrates container best practices, layer caching optimization, and runtime environment configuration.

## Key DevOps Concepts Demonstrated
* **Slim Base Images:** Built on `python:3.12-slim` to minimize image footprint and attack surface.
* **Layer Caching Optimization:** Separates `requirements.txt` installation from application source code to speed up rebuilds.
* **Build Context Hygiene:** Uses `.dockerignore` to exclude unnecessary local files from the image.
* **Twelve-Factor Configuration:** Injects environment settings (`APP_ENV`) dynamically at runtime without modifying code.
* **Health Checks:** Exposes a `/health` endpoint suitable for container orchestrators and load balancers.

## Project Structure
* `app.py` — Flask REST API exposing `/` and `/health` endpoints.
* `Dockerfile` — Instructions for building the container image.
* `requirements.txt` — Pinned Python dependencies.
* `.dockerignore` — Files excluded from the Docker build context.

## Quick Start

### 1. Build the Image
```bash
docker build -t my-flask-api:v1 .
```

### 2. Run the Container
```bash
docker run -d -p 8080:5000 -e APP_ENV=production --name flask-container my-flask-api:v1
```

### 3. Verify Endpoints
```bash
curl http://localhost:8080
curl http://localhost:8080/health
```
EOF
