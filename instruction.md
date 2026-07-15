Analyze the Apache-style access log at `/app/access.log` and write a JSON report to
`/app/report.json`.

The report must be a JSON object with exactly these fields:

- `total_requests`: the number of non-empty log lines
- `unique_ips`: the number of distinct client IP addresses
- `top_path`: the most frequently requested path (the path portion of the quoted
  HTTP request)

Use JSON numbers for the two counts and a JSON string for `top_path`.
