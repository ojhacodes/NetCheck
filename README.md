# NetCheck – Network Test Automation Framework

## 1. Project Overview
NetCheck is a lightweight, Python-based network and API test automation framework designed to validate network connectivity, API functionality, and application performance. 

## 2. Problem Being Solved
Modern software relies heavily on network communications and microservices. Testing these connections often requires complex infrastructure. NetCheck solves this by providing a self-contained, reproducible testing environment that verifies TCP connectivity, API endpoints, and response latency without needing external paid services or heavy frameworks.

## 3. Architecture
The project uses a client-server architecture built in Docker Compose. The `mock-server` provides a simulated backend offering both HTTP/REST endpoints and a raw TCP socket. The `test-runner` executes the Python test suite against this backend.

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
Docker Environment
   |
   +------ Mock API Server (FastAPI on Port 8000)
   |
   +------ TCP Server (Asyncio on Port 5050)
   |
   v
Pytest Automation (Test Runner)
   |
   v
Test Report (report.html)
```

## 4. Technology Stack
- **Python 3.11+**: Core programming language.
- **Pytest & Pytest-HTML**: Test runner and reporting.
- **Requests & Socket**: HTTP testing and low-level network testing.
- **FastAPI**: Mock server implementation.
- **Docker & Docker Compose**: Containerization and isolated environments.
- **GitHub Actions**: CI/CD pipeline automation.

## 5. TCP/IP Concepts Used
- **TCP Handshake & Sockets**: Using Python's `socket` library to establish a connection (`AF_INET`, `SOCK_STREAM`), demonstrating understanding of the transport layer.
- **Ports & Bindings**: Mapping container ports to the host network.
- **Timeouts & Connection Refusals**: Handling network instability and explicitly expecting failure when ports are unreachable.
- **Application Layer (HTTP)**: Validating HTTP status codes (200, 404) and JSON payloads over the network.

## 6. How the Automated Tests Work
The tests are written in Pytest and use the `conftest.py` file to load configuration (`config.yaml`) and create reusable test fixtures (like the `api_base_url` and `tcp_address`). Tests are modularized into specific files based on their focus (TCP, API, Performance, Regression).

## 7. Functional Testing
`test_api.py` verifies the core behavior of the HTTP service. It checks that endpoints like `/health` and `/status` return the expected HTTP 200 codes and correct JSON payloads, and that invalid routes correctly return HTTP 404.

## 8. Regression Testing
`test_regression.py` uses Pytest's `@pytest.mark.parametrize` to run a single test function against multiple data sets (endpoints and expected status codes). This demonstrates how new endpoints can be easily added to the test suite to ensure future code changes don't break existing functionality.

## 9. Performance Testing
`test_performance.py` tests the latency of the API over multiple iterations. It calculates the average, minimum, and maximum response times and asserts that the average latency remains below a configurable threshold (e.g., 1000 ms).

## 10. Docker Setup
The environment is containerized. `mock_server/Dockerfile` defines the server image. `docker-compose.yml` orchestrates the services, exposes ports (8000 for API, 5050 for TCP), and configures a healthcheck to ensure the server is ready before tests begin.

## 11. GitHub Actions CI/CD
`.github/workflows/tests.yml` automates the pipeline on every push and pull request. It spins up the Docker Compose environment, waits for the healthcheck to pass, runs the Pytest suite, and uploads the generated HTML report as a build artifact.

## 12. How to Run Locally
Ensure you have Docker and Docker Compose installed.

**Option 1: Using the automated script**
```bash
./run_tests.sh
```

**Option 2: Manual execution**
```bash
docker compose up -d --build
# Wait for container to be ready
pip install -r requirements.txt
pytest --html=report.html --self-contained-html -v
docker compose down
```

## 13. Example Test Output
When running the tests, Pytest generates console output and an HTML report:

```text
tests/test_api.py::test_health_check PASSED
tests/test_tcp.py::test_tcp_connectivity PASSED
tests/test_performance.py::test_api_latency PASSED
...
--- Performance Results ---
Total Requests: 10
Average Latency: 3.25 ms
Minimum Latency: 2.10 ms
Maximum Latency: 5.40 ms
Threshold: 1000 ms
---------------------------
```

## 14. Failure Testing
The test suite includes a failure demonstration in `tests/test_regression.py::test_failure_detection`. It explicitly connects to an invalid port (9999) and verifies that a `ConnectionError` is correctly raised and caught. This proves the framework can reliably detect downtime.

## 15. Limitations
- Does not currently support HTTPS/TLS testing.
- The performance test measures sequential, single-threaded latency rather than concurrent load (which would require tools like Locust or JMeter).
- Does not include advanced network manipulation (e.g., packet loss injection).

## 16. Future Improvements
- Add concurrent load testing using `asyncio` or dedicated load tools.
- Implement token-based authentication testing on the API.
- Add an end-to-end UI test using Playwright.
- Integrate with a database to test data persistence and SQL migrations.

---

## 17. Proof of Execution

The framework has been successfully executed, passing all tests including TCP connectivity, API endpoints, and performance latency. Below is the console output from a verified run:

```text
============================= test session starts ==============================
platform darwin -- Python 3.9.6, pytest-8.4.2, pluggy-1.6.0 -- /Users/ayush/ojha/netcheck/venv/bin/python3
rootdir: /Users/ayush/ojha/netcheck
plugins: anyio-4.12.1, metadata-3.1.1, html-4.2.0
collecting ... collected 11 items

tests/test_api.py::test_health_check PASSED
tests/test_api.py::test_status_endpoint PASSED
tests/test_api.py::test_api_test_endpoint PASSED
tests/test_api.py::test_invalid_endpoint PASSED
tests/test_performance.py::test_api_latency 
--- Performance Results ---
Total Requests: 10
Average Latency: 0.79 ms
Minimum Latency: 0.75 ms
Maximum Latency: 0.84 ms
Threshold: 1000 ms
---------------------------
PASSED
tests/test_regression.py::test_endpoints_regression[/health-200] PASSED
tests/test_regression.py::test_endpoints_regression[/status-200] PASSED
tests/test_regression.py::test_endpoints_regression[/api/test-200] PASSED
tests/test_regression.py::test_endpoints_regression[/non-existent-404] PASSED
tests/test_regression.py::test_failure_detection PASSED
tests/test_tcp.py::test_tcp_connectivity PASSED

======================== 11 passed, 1 warning in 0.06s =========================
```

The HTML report generated by `pytest-html` is also saved locally as `report.html` alongside the source code.
