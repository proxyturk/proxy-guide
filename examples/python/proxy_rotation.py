# Get your proxy credentials at https://proxyturk.com
"""
Automatic proxy rotation system.

Provides a ProxyRotator class with round-robin and random rotation strategies,
health checking to remove dead proxies, and thread-safe implementation.
Demonstrates usage with multiple concurrent requests.

How to run:
    export PROXY_HOST="proxy.proxyturk.com"
    export PROXY_PORT="8080"
    export PROXY_USER="your_username"
    export PROXY_PASS="your_password"
    python proxy_rotation.py
"""

import os
import random
import threading
import requests
from typing import Literal

PROXY_HOST = os.getenv("PROXY_HOST", "proxy.proxyturk.com")
PROXY_PORT = os.getenv("PROXY_PORT", "8080")
PROXY_USER = os.getenv("PROXY_USER", "")
PROXY_PASS = os.getenv("PROXY_PASS", "")


class ProxyRotator:
    """
    Thread-safe proxy rotator with round-robin and random strategies.
    Supports health checking and automatic removal of dead proxies.
    """

    def __init__(
        self,
        proxies: list[dict[str, str]],
        strategy: Literal["round-robin", "random"] = "round-robin",
        health_check_url: str = "https://httpbin.org/ip",
    ) -> None:
        self._proxies = list(proxies)
        self._strategy = strategy
        self._health_check_url = health_check_url
        self._index = 0
        self._lock = threading.Lock()

    def _build_proxies_dict(self, proxy: dict[str, str]) -> dict[str, str]:
        """Convert proxy config to requests proxies format."""
        host = proxy["host"]
        port = proxy["port"]
        user = proxy.get("user", "")
        password = proxy.get("password", "")

        if user and password:
            url = f"http://{user}:{password}@{host}:{port}"
        else:
            url = f"http://{host}:{port}"

        return {"http": url, "https": url}

    def get_next(self) -> tuple[dict[str, str], dict[str, str]] | None:
        """Get next proxy based on rotation strategy. Thread-safe.
        Returns (requests_proxies_dict, config_dict) or None."""
        with self._lock:
            if not self._proxies:
                return None

            if self._strategy == "round-robin":
                proxy = self._proxies[self._index % len(self._proxies)]
                self._index += 1
            else:
                proxy = random.choice(self._proxies)

            return self._build_proxies_dict(proxy), proxy

    def health_check(self, proxy: dict[str, str]) -> bool:
        """Test if proxy is alive. Returns True if working."""
        try:
            response = requests.get(
                self._health_check_url,
                proxies=proxy,
                timeout=10,
            )
            return response.status_code == 200
        except requests.RequestException:
            return False

    def remove_dead_proxy(self, config: dict[str, str]) -> None:
        """Remove a dead proxy from the pool by config (host, port, etc)."""
        with self._lock:
            self._proxies = [
                p for p in self._proxies
                if not (p["host"] == config["host"] and p["port"] == config["port"])
            ]

    def get_healthy_proxy(self) -> dict[str, str] | None:
        """Get next proxy and verify it's healthy. Removes dead ones."""
        max_attempts = len(self._proxies) or 1
        for _ in range(max_attempts):
            result = self.get_next()
            if result is None:
                return None
            requests_proxy, config = result
            if self.health_check(requests_proxy):
                return requests_proxy
            self.remove_dead_proxy(config)
        return None

    @property
    def count(self) -> int:
        """Number of proxies in pool."""
        return len(self._proxies)


def main() -> None:
    # Build proxy list (example: single proxy, expand for multiple)
    base_proxy = {
        "host": PROXY_HOST,
        "port": PROXY_PORT,
        "user": PROXY_USER,
        "password": PROXY_PASS,
    }
    proxies = [base_proxy]

    print("=== Round-robin strategy ===")
    rotator = ProxyRotator(proxies, strategy="round-robin")
    for i in range(3):
        proxy = rotator.get_healthy_proxy()
        if proxy:
            try:
                r = requests.get("https://httpbin.org/ip", proxies=proxy, timeout=10)
                print(f"Request {i + 1} IP: {r.json().get('origin', 'N/A')}")
            except requests.RequestException as e:
                print(f"Request {i + 1} failed: {e}")
        else:
            print("No healthy proxy available")

    print("\n=== Random strategy ===")
    rotator_random = ProxyRotator(proxies, strategy="random")
    for i in range(3):
        result = rotator_random.get_next()
        proxy = result[0] if result else None
        if proxy:
            try:
                r = requests.get("https://httpbin.org/ip", proxies=proxy, timeout=10)
                print(f"Request {i + 1} IP: {r.json().get('origin', 'N/A')}")
            except requests.RequestException as e:
                print(f"Request {i + 1} failed: {e}")


if __name__ == "__main__":
    main()
