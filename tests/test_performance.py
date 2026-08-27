import time
import requests
import pytest

def test_api_latency(api_base_url, config):
    """
    Measure response time for API requests over multiple iterations
    and check against the configured threshold.
    """
    threshold_ms = config['LATENCY_THRESHOLD_MS']
    iterations = 10
    latencies = []
    
    for _ in range(iterations):
        start_time = time.time()
        response = requests.get(f"{api_base_url}/health", timeout=2)
        end_time = time.time()
        
        assert response.status_code == 200
        
        latency_ms = (end_time - start_time) * 1000
        latencies.append(latency_ms)
        
    avg_latency = sum(latencies) / len(latencies)
    min_latency = min(latencies)
    max_latency = max(latencies)
    
    print(f"\n--- Performance Results ---")
    print(f"Total Requests: {iterations}")
    print(f"Average Latency: {avg_latency:.2f} ms")
    print(f"Minimum Latency: {min_latency:.2f} ms")
    print(f"Maximum Latency: {max_latency:.2f} ms")
    print(f"Threshold: {threshold_ms} ms")
    print(f"---------------------------\n")
    
    assert avg_latency < threshold_ms, f"Average latency {avg_latency:.2f}ms exceeded threshold of {threshold_ms}ms"
