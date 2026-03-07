# ACEest Fitness & Gym

Flask web application for fitness and gym management, with a rules engine for member eligibility and program assignment. This repository implements automated CI/CD using GitHub Actions and Jenkins as part of a DevOps assignment.

---

## Table of Contents

- [Local Setup and Execution](#local-setup-and-execution)
- [Running Tests Manually](#running-tests-manually)
- [Docker](#docker)
- [CI/CD Overview](#cicd-overview)
- [Project Structure](#project-structure)

---

## Local Setup and Execution

**Prerequisites:** Python 3.9+, pip

1. **Clone the repository**
   ```bash
   git clone https://github.com/YOUR_USERNAME/aceest-fitness-gym.git
   cd aceest-fitness-gym
   ```

2. **Create and activate a virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate   # Linux/macOS
   # or: venv\Scripts\activate  # Windows
   ```

3. **Install dependencies**
   ```bash
   pip install --upgrade pip
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python app.py
   ```
   The API will be available at **http://localhost:5000**.

5. **Verify**
   - **Root:** http://localhost:5000/  
   - **Health:** http://localhost:5000/health  
   - **Rules:** http://localhost:5000/rules  

---

## Running Tests Manually

From the project root with the virtual environment activated:

```bash
# Run all tests with verbose output
pytest tests/ -v

# Run with coverage report
pytest tests/ --cov=app --cov-report=term-missing

# Run a specific test file
pytest tests/test_rules_engine.py -v
pytest tests/test_routes.py -v
```

**Lint (optional):**
```bash
flake8 app/ app.py --count --max-line-length=127
```

---

## Docker

**Build the image:**
```bash
docker build -t aceest-fitness-gym .
```

**Run the application:**
```bash
docker run -p 5000:5000 aceest-fitness-gym
```

**Run tests inside the container:**
```bash
docker run --rm aceest-fitness-gym pytest tests/ -v
```

---

## CI/CD Overview

### GitHub Actions (`.github/workflows/main.yml`)

The pipeline runs on every **push** and **pull_request** to `main` and `develop`.

| Stage | Description |
|-------|-------------|
| **Build & Lint** | Checkout code, set up Python 3.9, install dependencies from `requirements.txt`, run **flake8** for syntax and style checks. |
| **Docker Image Assembly** | Build the Docker image using the repository `Dockerfile`. Image is built with GitHub Actions cache for faster runs. |
| **Automated Testing** | Run **pytest** inside the built container (`docker run ... pytest tests/ -v`) to validate the application in the same environment used for deployment. |

All stages must pass for the workflow to succeed. The pipeline does not push the image to a registry; it validates build and tests only.

### Jenkins (BUILD & Quality Gate)

Jenkins is used as a **secondary validation layer**: it pulls the latest code from GitHub and runs a clean build and tests in a controlled environment.

**Configuration steps:**

1. **New Item** → **Pipeline** → name (e.g. `aceest-fitness-gym`).
2. **Pipeline** → *Definition*: **Pipeline script from SCM**.
3. **SCM**: **Git** → Repository URL: `https://github.com/YOUR_USERNAME/aceest-fitness-gym.git` (use your repo URL). For public repos, credentials can be left blank.
4. **Script Path**: `Jenkinsfile`.
5. **Build Triggers**:  
   - **GitHub hook trigger** (after configuring the webhook in GitHub: Settings → Webhooks → Payload URL = `http://JENKINS_URL/github-webhook/`),  
   - and/or **Poll SCM** (e.g. `H/5 * * * *` to poll every 5 minutes).
6. Save and run **Build Now**.

**Jenkins pipeline stages (see `Jenkinsfile`):**

- **Checkout** – clone from GitHub.
- **Build & Lint** – create venv, install dependencies, run flake8.
- **Test** – run `pytest tests/ -v`.
- **Docker Build** – `docker build -t aceest-fitness-gym:$BUILD_NUMBER .`.

If any stage fails, the build is marked failed and the pipeline stops.

---

## Project Structure

```
aceest-fitness-gym/
├── app/
│   ├── __init__.py      # Flask app factory
│   ├── routes.py        # API endpoints (/, /health, /members/process, /rules, etc.)
│   └── rules_engine.py  # Member eligibility rules logic
├── tests/
│   ├── test_routes.py       # Pytest: API routes and responses
│   └── test_rules_engine.py # Pytest: rules engine logic
├── app.py                  # Application entry point
├── requirements.txt        # Python dependencies
├── Dockerfile              # Container build (production)
├── .dockerignore
├── Jenkinsfile             # Jenkins pipeline definition
├── .github/workflows/
│   └── main.yml            # GitHub Actions CI/CD
├── create_dev_env.sh       # Optional setup script
└── README.md               # This file
```

---

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/` | Service info and list of endpoints |
| GET | `/health` | Health check |
| POST | `/members/process` | Submit member data; returns eligibility and best program (JSON body) |
| GET | `/members/<member_id>/eligibility` | Get eligibility for a member (mock data) |
| GET | `/rules` | List all active rules |

---

## License

For educational use as part of the DevOps assignment.
