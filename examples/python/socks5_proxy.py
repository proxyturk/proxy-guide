# Get your proxy credentials at https://proxyturk.com
"""
SOCKS5 proxy usage with requests and PySocks.

This script demonstrates both authenticated and unauthenticated SOCKS5 proxy
usage. PySocks must be installed for SOCKS support in requests.

How to run:
    pip install requests PySocks
    export PROXY_HOST="proxy.proxyturk.com"
    export PROXY_PORT="1080"
    export PROXY_USER="your_username"  # Optional for unauthenticated
    export PROXY_PASS="your_password"  # Optional for unauthenticated
    python socks5_proxy.py
"""

import os
import requests

PROXY_HOST = os.getenv("PROXY_HOST", "proxy.proxyturk.com")
PROXY_PORT = os.getenv("PROXY_PORT", "1080")
PROXY_USER = os.getenv("PROXY_USER", "")
PROXY_PASS = os.getenv("PROXY_PASS", "")


def build_socks5_proxy_url() -> str:
    """Build SOCKS5 proxy URL. Supports both authenticated and unauthenticated."""
    if PROXY_USER and PROXY_PASS:
        return f"socks5://{PROXY_USER}:{PROXY_PASS}@{PROXY_HOST}:{PROXY_PORT}"
    return f"socks5://{PROXY_HOST}:{PROXY_PORT}"


def main() -> None:
    proxy_url = build_socks5_proxy_url()
    proxies = {
        "http": proxy_url,
        "https": proxy_url,
    }

    print("Testing SOCKS5 proxy...")
    try:
        response = requests.get(
            "https://httpbin.org/ip",
            proxies=proxies,
            timeout=15,
        )
        response.raise_for_status()
        data = response.json()
        print(f"Response IP: {data.get('origin', 'N/A')}")
        print("SOCKS5 proxy is working!")
    except requests.RequestException as e:
        print(f"SOCKS5 Error: {e}")
        print("Make sure PySocks is installed: pip install PySocks")


if __name__ == "__main__":
    main()
