import pytest
from app import create_app

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_health_endpoint(client):
    """Test the health check endpoint"""
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data['status'] == 'healthy'

def test_index_endpoint(client):
    """Test the root endpoint"""
    response = client.get('/')
    assert response.status_code == 200
    data = response.get_json()
    assert 'service' in data
    assert 'endpoints' in data

def test_process_member_missing_fields(client):
    """Test member processing with missing fields"""
    response = client.post('/members/process', json={})
    assert response.status_code == 400
    data = response.get_json()
    assert 'error' in data

def test_process_member_valid(client):
    """Test member processing with valid data"""
    member_data = {
        "member_id": "MEM001",
        "age": 28,
        "membershipType": "premium",
        "attendance_rate": 85,
        "membership_duration_months": 15,
        "referral_count": 2
    }
    response = client.post('/members/process', json=member_data)
    assert response.status_code == 200
    data = response.get_json()
    assert data['member_id'] == 'MEM001'
    assert 'eligible_programs' in data