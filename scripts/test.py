"""Checks every recipe against the running stack."""
import http.client, json, os, ssl

HOST = "localhost"
HTTP, HTTPS = int(os.getenv("HTTP_PORT", 8080)), int(os.getenv("HTTPS_PORT", 8443))
TLS = ssl._create_unverified_context()  # self-signed certificate, local testing only

def get(path, headers={}, secure=True):
    con = (http.client.HTTPSConnection(HOST, HTTPS, context=TLS, timeout=5) if secure
           else http.client.HTTPConnection(HOST, HTTP, timeout=5))
    con.request("GET", path, headers=headers)
    r = con.getresponse()
    return r.status, dict(r.getheaders()), r.read()

def check(name, ok):
    print("PASS" if ok else "FAIL", name)
    assert ok, name

check("HTTP redirects to HTTPS", get("/", secure=False)[0] == 301)
check("load balancing uses both servers", {json.loads(get("/")[2])["server"] for _ in range(10)} == {"app1", "app2"})
check("gzip", get("/", {"Accept-Encoding": "gzip"})[1].get("Content-Encoding") == "gzip")
first, second = get("/cached/test"), get("/cached/test")
check("cache hit", second[1].get("X-Cache-Status") == "HIT" and first[2] == second[2])
check("rate limit returns 429", 429 in [get("/limited/")[0] for _ in range(10)])
check("security header", get("/")[1].get("X-Content-Type-Options") == "nosniff")
