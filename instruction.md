Analyze the Apache-style access log at `/app/access.log` and write the summary report to `/app/out.json`.

The output must be valid JSON with exactly these fields:

- `total_requests`: the total number of non-empty log entries.
- `unique_ips`: the number of distinct client IP addresses.
- `top_path`: the URL path requested most frequently. If multiple paths tie, use the lexicographically smallest path.

Success criteria:

1. Read and analyze `/app/access.log`.
2. Count each non-empty log entry as one request.
3. Count the distinct client IP addresses.
4. Count requests by URL path and determine the most frequently requested path.
5. Write the resulting JSON object to `/app/out.json`.
6. Ensure `/app/out.json` is valid JSON and contains exactly the required fields.
