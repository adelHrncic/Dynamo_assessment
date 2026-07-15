# Access log summary report

An Apache-style access log is located at `/app/access.log`. Each line uses the
common log format, e.g.:

```
192.168.0.1 - - [16/Jun/2026:10:00:01 +0000] "GET /index.html HTTP/1.1" 200 1024
```

Parse the log and write a JSON summary report to `/app/report.json`.

The report must be a single JSON object with exactly these three keys:

```json
{
  "total_requests": <int>,
  "unique_ips": <int>,
  "top_path": "<string>"
}
```

## Success criteria

1. The file `/app/report.json` exists and contains valid JSON.
2. The JSON is an object with exactly the keys `total_requests`, `unique_ips`,
   and `top_path` — no extra keys.
3. `total_requests` is an integer: the number of non-empty lines in
   `/app/access.log`.
4. `unique_ips` is an integer: the number of distinct client IP addresses
   (the first whitespace-separated field of each line).
5. `top_path` is a string: the request path that appears most often in the
   quoted request lines (e.g. `/index.html`), including the leading `/`.
