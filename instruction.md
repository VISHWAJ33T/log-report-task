An Apache-style access log is at `/app/access.log`. Parse it and write a summary
report to `/app/report.json` as a single JSON object with exactly these keys:

- `total_requests` (integer): the number of request lines in the log.
- `unique_ips` (integer): the number of distinct client IP addresses (the first
  whitespace-separated field on each line).
- `top_path` (string): the request path (the path token inside the quoted request,
  e.g. `/index.html`) that appears on the most lines. If several tie, any one of the
  most frequent paths is acceptable.

Blank lines, if any, are not requests and must not be counted.

Success criteria:

1. `/app/report.json` exists and contains a single valid JSON object.
2. `total_requests` equals the number of request lines in the log.
3. `unique_ips` equals the number of distinct client IP addresses.
4. `top_path` is the most frequently requested path.
