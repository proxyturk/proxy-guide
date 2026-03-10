# Get your proxy credentials at https://proxyturk.com
"""
Basic HTTP proxy usage with the requests library.

This script demonstrates how to make HTTP and HTTPS requests through a proxy
using environment variables for credentials. It fetches the current IP from
httpbin.org to verify the proxy is working.

How to run:
    export PROXY_HOST="proxy.proxyturk.com"
    export PROXY_PORT="8080"
    export PROXY_USER="your_username"
    export PROXY_PASS="your_password"
    python basic_proxy.py
"""

import os
import requests

# Load proxy from environment variables
PROXY_HOST = os.getenv("PROXY_HOST", "proxy.proxyturk.com")
PROXY_PORT = os.getenv("PROXY_PORT", "8080")
PROXY_USER = os.getenv("PROXY_USER", "")
PROXY_PASS = os.getenv("PROXY_PASS", "")


def build_proxy_url(protocol: str = "http") -> str:
    """Build proxy URL for the given protocol (http or https)."""
    if PROXY_USER and PROXY_PASS:
        return f"{protocol}://{PROXY_USER}:{PROXY_PASS}@{PROXY_HOST}:{PROXY_PORT}"
    return f"{protocol}://{PROXY_HOST}:{PROXY_PORT}"


def main() -> None:
    proxies = {
        "http": build_proxy_url("http"),
        "https": build_proxy_url("https"),
    }

    print("Testing HTTP proxy...")
    try:
        response = requests.get(
            "http://httpbin.org/ip",
            proxies=proxies,
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
        print(f"HTTP Response IP: {data.get('origin', 'N/A')}")
    except requests.RequestException as e:
        print(f"HTTP Error: {e}")

    print("\nTesting HTTPS proxy...")
    try:
        response = requests.get(
            "https://httpbin.org/ip",
            proxies=proxies,
            timeout=10,
        )
        response.raise_for_status()
        data = response.json()
        print(f"HTTPS Response IP: {data.get('origin', 'N/A')}")
    except requests.RequestException as e:
        print(f"HTTPS Error: {e}")


if __name__ == "__main__":
    main()
