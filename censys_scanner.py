"""Censys Scanner — search hosts and certificates."""
import requests, argparse, os, sys
from requests.auth import HTTPBasicAuth

API_ID = os.environ.get("CENSYS_API_ID", "")
API_SECRET = os.environ.get("CENSYS_API_SECRET", "")
AUTH = HTTPBasicAuth(API_ID, API_SECRET)
BASE = "https://search.censys.io/api/v2"

def search_hosts(query, n=5):
    r = requests.get(f"{BASE}/hosts/search", params={"q": query, "per_page": n}, auth=AUTH, timeout=30)
    d = r.json()
    print(f"Total: {d['result']['total']:,}")
    for h in d["result"]["hits"]:
        svcs = [f"{s['port']}/{s.get('service_name','?')}" for s in h.get("services",[])]
        print(f"  {h['ip']} | {', '.join(svcs)} | {h.get('location',{}).get('country','?')}")

def lookup_ip(ip):
    r = requests.get(f"{BASE}/hosts/{ip}", auth=AUTH, timeout=30)
    if r.status_code == 200:
        h = r.json()["result"]
        for s in h.get("services",[]):
            tls = "🔒" if s.get("tls") else ""
            print(f"  {s['port']}: {s.get('service_name','?')} {tls}")

def search_certs(query, n=5):
    r = requests.get(f"{BASE}/certificates/search", params={"q": query, "per_page": n}, auth=AUTH, timeout=30)
    for c in r.json()["result"]["hits"]:
        names = c.get("names",[])[:3]
        print(f"  {c.get('fingerprint_sha256','?')[:16]}... | {', '.join(names)}")

def main():
    p = argparse.ArgumentParser(description="Censys Scanner")
    p.add_argument("--search", help="Host search query")
    p.add_argument("--ip", help="IP lookup")
    p.add_argument("--certs", help="Certificate search query")
    a = p.parse_args()
    if not API_ID: print("Set CENSYS_API_ID and CENSYS_API_SECRET", file=sys.stderr); sys.exit(1)
    if a.search: search_hosts(a.search)
    elif a.ip: lookup_ip(a.ip)
    elif a.certs: search_certs(a.certs)
    else: p.error("Provide --search, --ip, or --certs")

if __name__ == "__main__":
    main()
