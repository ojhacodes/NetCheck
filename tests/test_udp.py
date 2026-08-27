import socket
import pytest

def test_udp_connectivity(udp_address):
    """
    Test that the UDP server is reachable, can receive messages,
    and returns the expected response.
    """
    host, port = udp_address
    timeout_seconds = 2.0
    
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as s:
        s.settimeout(timeout_seconds)
        
        try:
            # Send data to the UDP server
            message = b"PING"
            s.sendto(message, (host, port))
            
            # Test receiving data
            data, server = s.recvfrom(1024)
            response = data.decode('utf-8').strip()
            assert response == "NETCHECK_UDP_OK", f"Unexpected UDP response: {response}"
        except socket.timeout:
            pytest.fail("Timeout while waiting for UDP response.")
        except Exception as e:
            pytest.fail(f"Failed to communicate with UDP server at {host}:{port}. Error: {e}")
