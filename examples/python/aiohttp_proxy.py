# Get your proxy credentials at https://proxyturk.com
"""
Async proxy usage with aiohttp.

Demonstrates async HTTP and SOCKS5 proxy support, concurrent requests through
multiple proxies, and asyncio.gather for parallel execution. Includes a
performance comparison (sequential vs concurrent).

How to run:
    pip install aiohttp aiohttp-socks
    export PROXY_HOST="proxy.proxyturk.com"
    export PROXY_PORT="8080"
    export PROXY_USER="your_username"
    export PROXY_PASS="your_password"
    python aiohttp_proxy.py
"""

import asyncio
import os
import time
import aiohttp
from aiohttp_socks import ProxyConnector

PROXY_HOST = os.getenv("PROXY_HOST", "proxy.proxyturk.com")
PROXY_PORT = os.getenv("PROXY_PORT", "8080")
PROXY_USER = os.getenv("PROXY_USER", "")
PROXY_PASS = os.getenv("PROXY_PASS", "")
TEST_URL = "https://httpbin.org/ip"


def get_http_proxy_url() -> str:
    """Build HTTP proxy URL for aiohttp."""
    if PROXY_USER and PROXY_PASS:
        return f"http://{PROXY_USER}:{PROXY_PASS}@{PROXY_HOST}:{PROXY_PORT}"
    return f"http://{PROXY_HOST}:{PROXY_PORT}"


async def run_http_proxy() -> None:
    """Async HTTP proxy - single request."""
    proxy_url = get_http_proxy_url()
    async with aiohttp.ClientSession() as session:
        async with session.get(
            TEST_URL,
            proxy=proxy_url,
            timeout=aiohttp.ClientTimeout(total=15),
        ) as resp:
            data = await resp.json()
            print(f"HTTP Proxy IP: {data.get('origin', 'N/A')}")


async def run_socks5_proxy() -> None:
    """Async SOCKS5 proxy - single request."""
    if PROXY_USER and PROXY_PASS:
        connector = ProxyConnector.from_url(
            f"socks5://{PROXY_USER}:{PROXY_PASS}@{PROXY_HOST}:{PROXY_PORT}"
        )
    else:
        connector = ProxyConnector.from_url(f"socks5://{PROXY_HOST}:{PROXY_PORT}")

    async with aiohttp.ClientSession(connector=connector) as session:
        async with session.get(TEST_URL, timeout=aiohttp.ClientTimeout(total=15)) as resp:
            data = await resp.json()
            print(f"SOCKS5 Proxy IP: {data.get('origin', 'N/A')}")


async def concurrent_requests(count: int = 5) -> list[dict | None]:
    """Make concurrent requests through the same proxy using asyncio.gather."""
    proxy_url = get_http_proxy_url()
    async with aiohttp.ClientSession() as session:
        tasks = [
            session.get(TEST_URL, proxy=proxy_url, timeout=aiohttp.ClientTimeout(total=15))
            for _ in range(count)
        ]
        responses = await asyncio.gather(*tasks, return_exceptions=True)
        results = []
        for r in responses:
            if isinstance(r, Exception):
                print(f"Error: {r}")
                results.append(None)
            else:
                try:
                    data = await r.json()
                    results.append(data)
                except Exception as e:
                    results.append(None)
                    print(f"Parse error: {e}")
        return results


async def main() -> None:
    print("=== Async HTTP Proxy ===")
    try:
        await run_http_proxy()
    except Exception as e:
        print(f"HTTP Proxy Error: {e}")

    print("\n=== Async SOCKS5 Proxy ===")
    try:
        await run_socks5_proxy()
    except Exception as e:
        print(f"SOCKS5 Proxy Error: {e}")
        print("Install aiohttp-socks: pip install aiohttp-socks")

    print("\n=== Concurrent Requests (5 parallel) ===")
    start = time.perf_counter()
    results = await concurrent_requests(5)
    elapsed = time.perf_counter() - start
    for i, r in enumerate(results):
        if r:
            print(f"  Request {i + 1} IP: {r.get('origin', 'N/A')}")
    print(f"  Total time: {elapsed:.2f}s (concurrent)")

    print("\n=== Performance: Sequential vs Concurrent ===")
    proxy_url = get_http_proxy_url()
    n = 3

    # Sequential
    start = time.perf_counter()
    async with aiohttp.ClientSession() as session:
        for _ in range(n):
            async with session.get(
                TEST_URL, proxy=proxy_url, timeout=aiohttp.ClientTimeout(total=15)
            ) as _:
                pass
    seq_time = time.perf_counter() - start
    print(f"  Sequential ({n} requests): {seq_time:.2f}s")

    # Concurrent
    start = time.perf_counter()
    async with aiohttp.ClientSession() as session:
        tasks = [
            session.get(TEST_URL, proxy=proxy_url, timeout=aiohttp.ClientTimeout(total=15))
            for _ in range(n)
        ]
        await asyncio.gather(*tasks)
    conc_time = time.perf_counter() - start
    print(f"  Concurrent ({n} requests): {conc_time:.2f}s")
    print(f"  Speedup: {seq_time / conc_time:.1f}x")


if __name__ == "__main__":
    asyncio.run(main())
