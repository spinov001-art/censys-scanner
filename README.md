# Censys Scanner 🔍

Python tool for searching Internet hosts and TLS certificates via Censys API. The Shodan alternative with superior certificate intelligence.

## Features

- **Host search** — find devices by service, port, country
- **Host lookup** — detailed info for any IP
- **Certificate search** — query 7B+ TLS certificates
- **Attack surface mapping** — find all services in your IP range

## Quick Start

```bash
pip install requests
export CENSYS_API_ID=your-id
export CENSYS_API_SECRET=your-secret
python censys_scanner.py --search "services.service_name: ELASTICSEARCH"
python censys_scanner.py --ip 1.1.1.1
python censys_scanner.py --certs "names: example.com"
```

## Free tier: 250 queries/month

Get your API key at [search.censys.io](https://search.censys.io/register)

## Related Security Tools

- [shodan-scanner](https://github.com/spinov001-art/shodan-scanner) — Shodan API scanner
- [nvd-vulnerability-scanner](https://github.com/spinov001-art/nvd-vulnerability-scanner) — NVD CVE scanner
- [virustotal-scanner](https://github.com/spinov001-art/virustotal-scanner) — 70+ AV engines
- [hibp-password-checker](https://github.com/spinov001-art/hibp-password-checker) — Breach checker

📖 [Full Tutorial](https://dev.to/0012303/censys-has-a-free-api-the-shodan-alternative-for-internet-wide-scanning-19pa) | 🔗 📧 **spinov001@gmail.com** — custom quote in 2 hours
