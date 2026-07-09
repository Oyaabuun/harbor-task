import json
from pathlib import Path

# Verification for Success Criterion 1: The report must be a valid JSON file saved at /app/report.json
def test_criterion_1_report_exists_and_valid_json():
    """Verify that /app/report.json exists and is a valid JSON file."""
    report_path = Path("/app/report.json")
    assert report_path.exists(), "report.json file was not created"
    
    try:
        with open(report_path, "r") as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        assert False, f"report.json is not valid JSON: {e}"
        
    assert isinstance(data, dict), "report.json does not contain a JSON object"

# Verification for Success Criterion 2: The report must contain the key "total_requests" mapping to the integer number of total requests
def test_criterion_2_total_requests():
    """Verify that the total requests count is correct."""
    with open("/app/report.json", "r") as f:
        data = json.load(f)
    assert "total_requests" in data, "Key 'total_requests' is missing from report"
    assert data["total_requests"] == 6, f"Expected total_requests to be 6, got {data['total_requests']}"

# Verification for Success Criterion 3: The report must contain the key "unique_ips" mapping to the integer number of unique client IP addresses
def test_criterion_3_unique_ips():
    """Verify that the unique IPs count is correct."""
    with open("/app/report.json", "r") as f:
        data = json.load(f)
    assert "unique_ips" in data, "Key 'unique_ips' is missing from report"
    assert data["unique_ips"] == 3, f"Expected unique_ips to be 3, got {data['unique_ips']}"

# Verification for Success Criterion 4: The report must contain the key "top_path" mapping to the string path of the most requested resource
def test_criterion_4_top_path():
    """Verify that the top path is correct."""
    with open("/app/report.json", "r") as f:
        data = json.load(f)
    assert "top_path" in data, "Key 'top_path' is missing from report"
    assert data["top_path"] == "/index.html", f"Expected top_path to be '/index.html', got {data['top_path']}"
