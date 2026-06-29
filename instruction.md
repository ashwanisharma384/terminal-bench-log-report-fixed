# Parse Access Log to JSON Report

An Apache-style web server access log is available in your workspace at `/app/access.log`. Analyze the records within this file to calculate high-level traffic summary metrics.

### Success Criteria
1. Generate a summary report file and save it exactly at `/app/report.json`.
2. The file must contain a valid JSON object with the following exact keys:
   - `total_requests`: (Integer) The total count of request rows found in the log.
   - `unique_ips`: (Integer) The count of distinct client IP addresses.
   - `top_path`: (String) The absolute URL path that was requested most frequently.
3. Your final parsed metrics must be accurate and completely account for all log entries present in the input file.
