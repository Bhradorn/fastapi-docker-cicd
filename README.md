A minimal FastAPI service containerized with a **multi-stage Dockerfile** (non-root user + native `HEALTHCHECK`), tested with **`pytest`**, and wired to **GitHub Actions CI**.

## Project Structure

    .
    ├── app/
    │   └── main.py
    ├── tests/
    │   └── test_main.py
    ├── .github/
    │   └── workflows/
    │       └── ci.yml
    ├── Dockerfile
    ├── .dockerignore
    ├── pyproject.toml
    ├── requirements.txt
    └── .gitignore

## Local Test & Docker Run

    python3 -m venv .venv
    source .venv/bin/activate
    pip install -r requirements.txt
    python -m pytest -v
    deactivate

    docker build -t fastapi-docker-cicd:local .
    docker run --rm -d --name fastapi-demo -p 8000:8000 fastapi-docker-cicd:local
    curl -s http://localhost:8000/health
    docker rm -f fastapi-demo
