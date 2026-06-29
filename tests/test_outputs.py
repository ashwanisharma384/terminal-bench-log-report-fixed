import json
from pathlib import Path

def test_criterion_1_report_file_exists():
    """Verifies Success Criterion 1: A report file must be generated precisely at /app/report.json."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "The output file /app/report.json does not exist."

def test_criterion_2_valid_json_format():
    """Verifies Success Criterion 2: The report must be a valid JSON object containing total_requests, unique_ips, and top_path."""
    report_path = Path("/app/report.json")
    try:
        with open(report_path, "r") as f:
            data = json.load(f)
    except json.JSONDecodeError:
        assert False, "/app/report.json is not valid JSON."
    
    assert isinstance(data, dict), "The top-level JSON structure must be an object."
    for key in ["total_requests", "unique_ips", "top_path"]:
        assert key in data, f"Required JSON key '{key}' is missing from the report."

def test_criterion_3_correct_metrics():
    """Verifies Success Criterion 3: Total requests must be 6, unique IPs must be 3, and top path must be /index.html."""
    with open("/app/report.json", "r") as f:
        data = json.load(f)
        
    assert data["total_requests"] == 6, f"Expected 6 total_requests, got {data['total_requests']}"
    assert data["unique_ips"] == 3, f"Expected 3 unique_ips, got {data['unique_ips']}"
    assert data["top_path"] == "/index.html", f"Expected top_path to be '/index.html', got '{data['top_path']}'"
