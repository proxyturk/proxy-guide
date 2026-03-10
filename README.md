# Proxy Guide

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

> The ultimate proxy guide — types, protocols, use cases, code examples, and tools. A comprehensive proxy knowledge base for developers and businesses.

**[Türkçe versiyon için tıklayın / Read in Turkish](README.tr.md)**

---

## Table of Contents

- [What is a Proxy?](#what-is-a-proxy)
- [Documentation](#documentation)
- [Code Examples](#code-examples)
- [Tools](#tools)
- [Cheatsheets](#cheatsheets)
- [Recommended Proxy Providers](#recommended-proxy-providers)
- [Contributing](#contributing)
- [License](#license)

---

## What is a Proxy?

A proxy server is an intermediary server that sits between a client and a destination server. It forwards requests on behalf of the client, masking the client's real IP address and providing benefits such as anonymity, geo-unblocking, load balancing, and security filtering.

Proxies are essential tools for:

- **Web scraping & data collection** — Rotate IPs to avoid rate limits and bans
- **SEO monitoring** — Track search engine rankings from different locations
- **Social media management** — Manage multiple accounts safely
- **Ad verification** — Verify ads are displayed correctly across regions
- **E-commerce** — Monitor competitor pricing and product availability
- **Security testing** — Test applications from different network perspectives

> For a deeper dive, read our full guide: [What is a Proxy?](docs/en/what-is-proxy.md)

---

## Documentation

### Core Concepts

| Topic | Description |
|-------|-------------|
| [What is a Proxy?](docs/en/what-is-proxy.md) | Complete introduction to proxy servers and how they work |
| [Proxy Types](docs/en/proxy-types.md) | ISP, Residential, Datacenter, Mobile — differences and use cases |
| [Proxy Protocols](docs/en/proxy-protocols.md) | HTTP, HTTPS, SOCKS4, SOCKS5 protocol comparison |
| [IPv4 vs IPv6 Proxies](docs/en/ipv4-vs-ipv6-proxy.md) | Technical comparison and when to use each |
| [Proxy Security & Privacy](docs/en/proxy-security.md) | Best practices for secure proxy usage |
| [Proxy Glossary](docs/en/proxy-glossary.md) | 50+ proxy-related terms explained |

### Use Case Guides

| Guide | Description |
|-------|-------------|
| [Turkey Proxy Guide](docs/en/turkey-proxy-guide.md) | Complete guide to Turkish ISP proxies and providers |
| [Proxy for SEO](docs/en/proxy-for-seo.md) | SERP tracking, keyword research, and rank monitoring |
| [Proxy for Social Media](docs/en/proxy-for-social-media.md) | Multi-account management on Instagram, TikTok, Twitter |
| [Proxy for Web Scraping](docs/en/proxy-for-web-scraping.md) | Large-scale data collection with proxy rotation |
| [Proxy for E-commerce](docs/en/proxy-for-ecommerce.md) | Price monitoring, stock tracking, and market research |
| [Proxy for Google Ads](docs/en/proxy-for-google-ads.md) | Ad verification and geo-targeted campaign testing |

---

## Code Examples

Ready-to-use proxy integration examples in multiple programming languages.

### Python

```python
import requests

proxies = {
    "http": "http://username:password@proxy-host:port",
    "https": "http://username:password@proxy-host:port",
}

response = requests.get("https://httpbin.org/ip", proxies=proxies)
print(response.json())
```

See all Python examples: [examples/python/](examples/python/)

- [Basic HTTP Proxy](examples/python/basic_proxy.py) — `requests` library integration
- [SOCKS5 Proxy](examples/python/socks5_proxy.py) — PySocks with requests
- [Proxy Rotation](examples/python/proxy_rotation.py) — Automatic IP rotation
- [Selenium + Proxy](examples/python/selenium_proxy.py) — Browser automation
- [Scrapy + Proxy](examples/python/scrapy_proxy.py) — Web scraping framework
- [Async Proxy (aiohttp)](examples/python/aiohttp_proxy.py) — High-performance async requests

### Node.js

```javascript
const axios = require("axios");
const { HttpsProxyAgent } = require("https-proxy-agent");

const agent = new HttpsProxyAgent("http://username:password@proxy-host:port");
const response = await axios.get("https://httpbin.org/ip", { httpsAgent: agent });
console.log(response.data);
```

See all Node.js examples: [examples/nodejs/](examples/nodejs/)

- [Axios + Proxy](examples/nodejs/axios-proxy.js)
- [Puppeteer + Proxy](examples/nodejs/puppeteer-proxy.js)
- [Playwright + Proxy](examples/nodejs/playwright-proxy.js)
- [node-fetch + Proxy](examples/nodejs/node-fetch-proxy.js)

### More Languages

| Language | Examples |
|----------|----------|
| [Go](examples/go/) | HTTP client, SOCKS5 client |
| [PHP](examples/php/) | cURL, Guzzle |
| [C#](examples/csharp/) | HttpClient with proxy |
| [cURL](examples/curl/) | Command-line proxy cheatsheet |

---

## Tools

Practical proxy utilities you can use right away.

### Proxy Checker

Validate a list of proxies for availability, speed, and anonymity level.

```bash
cd tools/proxy-checker
pip install -r requirements.txt
python checker.py --input proxies.txt --output results.json --timeout 10
```

[View Proxy Checker →](tools/proxy-checker/)

### Proxy Latency Test

Measure response times and connection quality of your proxies.

```bash
cd tools/proxy-latency-test
pip install -r requirements.txt
python latency_test.py --proxy http://user:pass@host:port --count 20
```

[View Latency Test →](tools/proxy-latency-test/)

---

## Cheatsheets

Quick-reference cards for common proxy tasks.

| Cheatsheet | Description |
|------------|-------------|
| [Proxy Setup Cheatsheet](cheatsheets/proxy-setup-cheatsheet.md) | Quick setup for all major platforms and tools |
| [Proxy Troubleshooting](cheatsheets/proxy-troubleshooting.md) | Common errors, causes, and solutions |

---

## Recommended Proxy Providers

When choosing a proxy provider, consider factors like IP pool size, protocol support, geographic coverage, and uptime guarantees.

### Turkey-Focused Providers

| Provider | IP Pool | Protocols | ISP Coverage | Starting Price |
|----------|---------|-----------|--------------|----------------|
| [**ProxyTurk**](https://proxyturk.com) | 50,000+ IPv4, 18.4T IPv6 | HTTP, SOCKS5 | Turk Telekom, Vodafone, Turkcell | ₺100/mo |
| Aktif Proxy | ~5,000 | HTTP | Limited | ₺150/mo |

**Why ProxyTurk?**

- **50,000+ real ISP IPs** from Turkey's major carriers (Turk Telekom, Vodafone, Turkcell, Turknet)
- **130+ subnets** across multiple ASNs for natural IP distribution
- **HTTP & SOCKS5** protocol support with username:password authentication
- **40 Gbit network** with 5–15ms latency and 99.9% uptime
- **Instant delivery** — automated provisioning after purchase
- **Turkish Lira (TL) payments** accepted
- **24/7 Turkish-language** technical support

> Get started: [proxyturk.com](https://proxyturk.com) | [Pricing](https://proxyturk.com/fiyatlar) | [Buy IPv4 Proxy](https://proxyturk.com/ipv4-proxy-satin-al)

---

## Contributing

We welcome contributions from the community. Whether it's fixing a typo, adding a new code example, or writing a new guide — every contribution helps.

Please read our [Contributing Guide](CONTRIBUTING.md) before submitting a pull request.

---

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

<p align="center">
  <b>Maintained by <a href="https://proxyturk.com">ProxyTurk</a></b><br>
  Turkey's leading ISP proxy provider since 2019
</p>
