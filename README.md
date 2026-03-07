# ACEest Fitness & Gym

Flask API for fitness and gym management with a rules engine for member eligibility. Includes CI/CD via GitHub Actions and Jenkins.

## Local setup

Python 3.9+ and pip required.

```bash
git clone https://github.com/YOUR_USERNAME/aceest-fitness-gym.git
cd aceest-fitness-gym
python3 -m venv venv
source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python app.py
```

API runs at http://localhost:5000. Try `/`, `/health`, `/rules`.

## Running tests

With venv active:

```bash
pytest tests/ -v
pytest tests/ --cov=app --cov-report=term-missing   # with coverage
```

Lint:

```bash
flake8 app/ app.py --count --max-line-length=127
```

## Docker

```bash
docker build -f dockerfile -t aceest-fitness-gym .
docker run -p 5000:5000 aceest-fitness-gym
```

Run tests inside the container:

```bash
docker run --rm aceest-fitness-gym pytest tests/ -v
```

## CI/CD

**GitHub Actions** (`.github/workflows/main.yml`) runs on push and pull_request to `main` and `develop`:

- Build & Lint: Python setup, install deps, flake8.
- Docker build using `dockerfile`, then pytest inside the container.

**Jenkins** runs the pipeline defined in `Jenkinsfile`: checkout, build & lint, pytest, docker build. Configure a Pipeline job with “Pipeline script from SCM”, point at this repo, script path `Jenkinsfile`. Use Poll SCM (e.g. `H/5 * * * *`) or a GitHub webhook to trigger. Full Jenkins setup: [docs/JENKINS_SETUP.md](docs/JENKINS_SETUP.md).

## Project layout

```
app/
  __init__.py    # app factory
  routes.py      # API routes
  rules_engine.py
tests/
  test_app.py
  test_routes.py
  test_rules_engine.py
app.py
requirements.txt
dockerfile
Jenkinsfile
.github/workflows/main.yml
```

## API

| Method | Path | Description |
|--------|------|-------------|
| GET | `/` | Service info and endpoints |
| GET | `/health` | Health check |
| POST | `/members/process` | Process member (JSON body) |
| GET | `/members/<id>/eligibility` | Member eligibility (mock) |
| GET | `/rules` | Active rules |
