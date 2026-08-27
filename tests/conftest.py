import os
import yaml
import pytest

def load_config():
    config_path = os.path.join(os.path.dirname(__file__), '..', 'config.yaml')
    with open(config_path, 'r') as f:
        config = yaml.safe_load(f)
    
    # Allow environment variables to override config
    return {
        "HOST": os.getenv("HOST", config.get("HOST", "127.0.0.1")),
        "API_PORT": int(os.getenv("API_PORT", config.get("API_PORT", 8000))),
        "TCP_PORT": int(os.getenv("TCP_PORT", config.get("TCP_PORT", 5050))),
        "UDP_PORT": int(os.getenv("UDP_PORT", config.get("UDP_PORT", 5051))),
        "LATENCY_THRESHOLD_MS": int(os.getenv("LATENCY_THRESHOLD_MS", config.get("LATENCY_THRESHOLD_MS", 1000))),
    }

@pytest.fixture(scope="session")
def config():
    return load_config()

@pytest.fixture(scope="session")
def api_base_url(config):
    return f"http://{config['HOST']}:{config['API_PORT']}"

@pytest.fixture(scope="session")
def tcp_address(config):
    return (config['HOST'], config['TCP_PORT'])

@pytest.fixture(scope="session")
def udp_address(config):
    return (config['HOST'], config['UDP_PORT'])
