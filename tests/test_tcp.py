import socket
import pytest

def test_tcp_connectivity(tcp_address):
    """
    Test that the TCP server is reachable, accepts connections,
    and returns the expected response.
    """
    host, port = tcp_address
    timeout_seconds = 2.0
    
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.settimeout(timeout_seconds)
        
        # Test connection
        try:
            s.connect((host, port))
        except (socket.timeout, ConnectionRefusedError) as e:
            pytest.fail(f"Failed to connect to TCP server at {host}:{port}. Error: {e}")
        
        # Test receiving data
        try:
            data = s.recv(1024)
            response = data.decode('utf-8').strip()
            assert response == "NETCHECK_OK", f"Unexpected TCP response: {response}"
        except socket.timeout:
            pytest.fail("Timeout while waiting for TCP response.")
