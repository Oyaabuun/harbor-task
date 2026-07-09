Analyze the Apache-style access log (`/app/access.log`) and generate a JSON summary report at `/app/report.json` with the following success criteria:

1. The report must be a valid JSON file saved at `/app/report.json`.
2. The report must contain the key "total_requests" mapping to the integer number of total requests.
3. The report must contain the key "unique_ips" mapping to the integer number of unique client IP addresses.
4. The report must contain the key "top_path" mapping to the string path of the most requested resource.
