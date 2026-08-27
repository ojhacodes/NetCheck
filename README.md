# NetCheck – Network Test Automation Framework

[![Tests](https://github.com/ojhacodes/NetCheck/actions/workflows/tests.yml/badge.svg)](https://github.com/ojhacodes/NetCheck/actions/workflows/tests.yml)

NetCheck is a Python/pytest network test automation framework for TCP/UDP connectivity, HTTP API functional testing, regression validation, and latency benchmarking in a reproducible Docker environment.

**Technology Stack:** Python · pytest · TCP/IP · FastAPI · Docker · GitHub Actions

## Key Features

- TCP connectivity testing
- UDP connectivity testing
- HTTP API functional testing
- Regression testing
- Failure/timeout detection
- API latency/performance testing
- Dockerized test environment
- GitHub Actions CI
- HTML test reporting

## Architecture

```text
Developer
   |
   v
GitHub
   |
   v
GitHub Actions
   |
   v
Docker Compose
   |
   +----------------+
   |                |
   v                v
FastAPI Server    TCP/UDP Server
(HTTP: 8000)      (Ports: 5050/5051)
   |                |
   +--------+-------+
            |
            v
       Python + pytest
            |
            v
       Test Report
```

## Project Structure

```text
.
├── .github/
│   └── workflows/
│       └── tests.yml            # CI/CD pipeline for GitHub Actions
├── mock_server/
│   ├── Dockerfile               # Container definition for the backend
│   ├── main.py                  # FastAPI (HTTP) + Asyncio (TCP/UDP) server
│   └── requirements.txt         # Server dependencies (fastapi, uvicorn)
├── tests/
│   ├── conftest.py              # Pytest fixtures and config loader
│   ├── test_api.py              # Functional HTTP tests (200, 404, JSON)
│   ├── test_performance.py      # API latency/performance testing
│   ├── test_regression.py       # Parametrized endpoint tests & failure demo
│   ├── test_tcp.py              # Low-level TCP socket connectivity tests
│   └── test_udp.py              # Low-level UDP socket connectivity tests
├── config.yaml                  # Central configuration (Host, Ports, Thresholds)
├── docker-compose.yml           # Orchestrates the containerized mock server
├── requirements.txt             # Testing dependencies (pytest, requests, etc.)
├── run_tests.sh                 # Bash script to run the Docker + Pytest flow
└── README.md                    # Project documentation
```

## How It Works

### TCP and UDP Testing
The framework uses Python's standard `socket` library to evaluate lower-level Transport protocols.
- **TCP**: Establishes an `AF_INET`, `SOCK_STREAM` connection, handles timeouts, and reads raw byte streams.
- **UDP**: Validates datagram-based connectivity via `AF_INET`, `SOCK_DGRAM`, ensuring non-blocking packet transmission.

### API Functional Testing
Uses `requests` to validate Application layer behaviors. Asserts correctness of HTTP status codes (200, 404) and JSON payloads.

### API Latency/Performance Testing
A lightweight performance check that measures sequential API response times against a defined threshold. It tracks maximum, minimum, and average latencies. (Note: This acts as a latency benchmark, not a large-scale concurrent load test).

### Docker Environment
The mock backend (`mock_server`) is completely self-contained in a Docker container. `docker-compose.yml` mounts the required ports and provides a health check to ensure the backend is available before tests execute.

## Running the Tests Locally

Ensure you have Docker and Docker Compose installed.

**Option 1: Automated Script**
```bash
./run_tests.sh
```

**Option 2: Manual Execution**
```bash
docker compose up -d --build
pip install -r requirements.txt
pytest --html=report.html --self-contained-html -v
docker compose down
```

## Results

The test suite generates both console output and an HTML report.

### Automated Test Execution

![Test Results](docs/screenshots/test-results.png)

### CI/CD Pipeline

![GitHub Actions](docs/screenshots/github-actions.png)

*(Screenshots demonstrate the successful execution of the pytest suite and the automated GitHub Actions continuous integration pipeline).*
