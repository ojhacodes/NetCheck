import requests
import pytest

# Regression tests for API endpoints
@pytest.mark.parametrize("endpoint, expected_status", [
    ("/health", 200),
    ("/status", 200),
    ("/api/test", 200),
    ("/non-existent", 404)
])
def test_endpoints_regression(api_base_url, endpoint, expected_status):
    """
    Regression test to ensure standard endpoints maintain their expected status codes.
    """
    response = requests.get(f"{api_base_url}{endpoint}", timeout=2)
    assert response.status_code == expected_status, f"Expected {expected_status} for {endpoint}, got {response.status_code}"

def test_failure_detection(api_base_url):
    """
    This test demonstrates the framework's ability to detect an unavailable service.
    
    By default, it expects a connection error when connecting to a deliberately 
    incorrect port, ensuring that failures are correctly raised.
    
    To see a real failure in the test report, you can modify the test to try 
    to connect to the good api_base_url but assert a failure, or stop the 
    Docker container and run pytest again.
    """
    # We deliberately connect to a wrong port to simulate an unreachable service
    bad_url = "http://127.0.0.1:9999"
    
    with pytest.raises(requests.exceptions.ConnectionError):
        requests.get(f"{bad_url}/health", timeout=1)
