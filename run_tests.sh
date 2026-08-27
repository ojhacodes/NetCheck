#!/bin/bash
set -e

echo "Starting test environment with Docker Compose..."
docker compose up -d --build

echo "Waiting for mock server to be healthy..."
for i in {1..15}; do
    if curl -s http://localhost:8000/health | grep '"status":"ok"' > /dev/null; then
        echo "Mock server is up and healthy!"
        break
    fi
    echo "Waiting for mock server..."
    sleep 2
done

echo "Installing test dependencies..."
pip install -r requirements.txt

echo "Running test suite..."
pytest --html=report.html --self-contained-html -v -s

echo "Tests completed. Report generated at report.html"

echo "Tearing down test environment..."
docker compose down
