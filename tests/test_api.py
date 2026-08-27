import requests
import pytest

def test_health_check(api_base_url):
    """Test that GET /health returns HTTP 200 and expected status."""
    response = requests.get(f"{api_base_url}/health", timeout=2)
    assert response.status_code == 200
    assert response.json() == {"status": "ok"}

def test_status_endpoint(api_base_url):
    """Test that GET /status returns running state."""
    response = requests.get(f"{api_base_url}/status", timeout=2)
    assert response.status_code == 200
    assert response.json().get("status") == "running"

def test_api_test_endpoint(api_base_url):
    """Test that GET /api/test returns expected JSON."""
    response = requests.get(f"{api_base_url}/api/test", timeout=2)
    assert response.status_code == 200
    assert response.json() == {"message": "success"}

def test_invalid_endpoint(api_base_url):
    """Test that invalid endpoint returns HTTP 404."""
    response = requests.get(f"{api_base_url}/invalid-path", timeout=2)
    assert response.status_code == 404
