"""
Unit tests for ACEest Fitness & Gym Flask API routes.
Validates service endpoints and response structure.
"""
import pytest
from app import create_app


@pytest.fixture
def client():
    """Create a test client for the Flask application."""
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c


def test_index_returns_service_info(client):
    """Root endpoint returns service name and endpoint list."""
    r = client.get("/")
    assert r.status_code == 200
    data = r.get_json()
    assert data["service"] == "ACEest Fitness & Gym API"
    assert "version" in data
    assert "endpoints" in data
    assert "/health" in data["endpoints"]


def test_health_returns_healthy(client):
    """Health check returns healthy status."""
    r = client.get("/health")
    assert r.status_code == 200
    data = r.get_json()
    assert data["status"] == "healthy"


def test_process_member_success(client):
    """POST /members/process with valid data returns eligibility result."""
    payload = {
        "member_id": "MEM001",
        "age": 30,
        "membershipType": "premium",
        "attendance_rate": 85,
        "membership_duration_months": 12,
        "referral_count": 2,
    }
    r = client.post("/members/process", json=payload)
    assert r.status_code == 200
    data = r.get_json()
    assert data["member_id"] == "MEM001"
    assert "eligible_programs" in data
    assert "best_program" in data


def test_process_member_missing_required_field(client):
    """POST /members/process with missing required field returns 400."""
    r = client.post("/members/process", json={"age": 30})
    assert r.status_code == 400
    data = r.get_json()
    assert "error" in data and "member_id" in data["error"]


def test_get_eligibility_returns_200(client):
    """GET /members/<id>/eligibility returns mock eligibility."""
    r = client.get("/members/MEM001/eligibility")
    assert r.status_code == 200
    data = r.get_json()
    assert data["member_id"] == "MEM001"
    assert "eligible_programs" in data
    assert "best_program" in data


def test_list_rules_returns_active_rules(client):
    """GET /rules returns list of active rules."""
    r = client.get("/rules")
    assert r.status_code == 200
    data = r.get_json()
    assert "total_rules" in data
    assert "rules" in data
    assert isinstance(data["rules"], list)
