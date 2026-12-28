# Nginx production recipes

A runnable setup: Nginx in front of two small Python servers.

| Recipe | Why | Try it |
|---|---|---|
| HTTPS redirect | No plain-text traffic | `curl -I http://localhost:8080` |
| Load balancing | Spreads requests, skips a failing server | `curl -k https://localhost:8443` (repeat) |
| Gzip | Smaller responses | `curl -kI --compressed https://localhost:8443` |
| Caching | Less load on the app | `curl -ki https://localhost:8443/cached/a` (twice) |
| Rate limiting | Slows abusive clients | `for i in $(seq 10); do curl -ks -o /dev/null -w "%{http_code}\n" https://localhost:8443/limited/; done` |

## Run
    sh scripts/make-cert.sh
    docker compose up -d
    python3 scripts/test.py

## Failover
Run `docker compose stop app1`, then call the site again: `app2` keeps answering.

## Notes
- `add_header` inside a location replaces the server-level ones, so `/cached/` repeats them.
- Never cache personal or logged-in responses.
- The certificate is self-signed and for local use only.
