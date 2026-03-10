# ProxyTurk Python Proxy Examples

Get your proxy credentials at https://proxyturk.com

This directory contains ready-to-run Python scripts for using ProxyTurk proxies. Each file is a complete, runnable script with a docstring explaining what it does and how to run it.

## Installation

```bash
# Create virtual environment (recommended)
python -m venv venv
source venv/bin/activate  # Linux/macOS
# or: venv\Scripts\activate  # Windows

# Install dependencies
pip install -r requirements.txt
```

## Proxy Credentials

To use proxies, create an account and get your proxy credentials at [proxyturk.com](https://proxyturk.com).

## Example Files

| File | Description | Required Dependencies |
|------|-------------|------------------------|
| `basic_proxy.py` | Basic HTTP/HTTPS proxy usage with requests | requests |
| `socks5_proxy.py` | SOCKS5 proxy usage (authenticated and unauthenticated) | requests, PySocks |
| `proxy_rotation.py` | Automatic proxy rotation (round-robin, random, health check) | requests |
| `selenium_proxy.py` | Selenium WebDriver with proxy (Chrome) | selenium |
| `scrapy_proxy.py` | Scrapy spider with proxy middleware | scrapy |
| `aiohttp_proxy.py` | Async HTTP and SOCKS5 proxy (parallel requests) | aiohttp, aiohttp-socks |

## Environment Variables

Most examples use the following environment variables:

```bash
export PROXY_HOST="proxy.proxyturk.com"
export PROXY_PORT="8080"
export PROXY_USER="your_username"
export PROXY_PASS="your_password"
```

## Quick Start

```bash
# Basic HTTP proxy test
python basic_proxy.py

# SOCKS5 proxy test
python socks5_proxy.py

# Proxy rotation demo
python proxy_rotation.py

# Selenium browser proxy test
python selenium_proxy.py

# Run Scrapy spider
scrapy runspider scrapy_proxy.py

# Async proxy performance test
python aiohttp_proxy.py
```

## License

These examples are provided by ProxyTurk. Visit [proxyturk.com](https://proxyturk.com) for more information.
