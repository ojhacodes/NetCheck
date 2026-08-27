#!/bin/bash
set -e
source venv/bin/activate

echo "Starting mock server..."
cd mock_server
uvicorn main:app --host 0.0.0.0 --port 8000 &
SERVER_PID=$!
cd ..

echo "Waiting for mock server to start..."
sleep 3

echo "Running tests..."
pytest --html=report.html --self-contained-html -v -s || true

echo "Shutting down mock server..."
kill $SERVER_PID
