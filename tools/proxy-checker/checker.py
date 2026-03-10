# Get your proxy credentials at https://proxyturk.com
"""
Proxy Checker — Validate proxies for availability, speed, and anonymity.

Usage:
    python checker.py --input proxies.txt
    python checker.py --input proxies.txt --output results.json --timeout 10 --threads 30

Supports HTTP, HTTPS, and SOCKS5 proxies with optional authentication.
"""

import argparse
import json
import sys
import time
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime, timezone
from urllib.parse import urlparse

import requests


JUDGE_URL = "https://httpbin.org/ip"
HEADERS_JUDGE_URL = "https://httpbin.org/headers"


def parse_proxy_url(proxy_line: str) -> dict:
    """Parse a proxy URL into its components."""
    line = proxy_line.strip()
    if not line or line.startswith("#"):
        return None

    if "://" not in line:
        line = f"http://{line}"

    parsed = urlparse(line)
    return {
        "scheme": parsed.scheme or "http",
        "host": parsed.hostname,
        "port": parsed.port,
        "username": parsed.username,
        "password": parsed.password,
        "raw": proxy_line.strip(),
    }


def build_proxy_dict(proxy_info: dict) -> dict:
    """Build a requests-compatible proxy dictionary."""
    scheme = proxy_info["scheme"]
    auth = ""
    if proxy_info["username"] and proxy_info["password"]:
        auth = f"{proxy_info['username']}:{proxy_info['password']}@"

    proxy_url = f"{scheme}://{auth}{proxy_info['host']}:{proxy_info['port']}"

    if scheme.startswith("socks"):
        return {"http": proxy_url, "https": proxy_url}
    return {"http": proxy_url, "https": proxy_url}


def detect_anonymity(proxy_dict: dict, timeout: int) -> str:
    """Detect proxy anonymity level by checking forwarded headers."""
    try:
        resp = requests.get(
            HEADERS_JUDGE_URL,
            proxies=proxy_dict,
            timeout=timeout,
            headers={"User-Agent": "ProxyChecker/1.0"},
        )
        headers = resp.json().get("headers", {})

        has_forwarded = any(
            key.lower() in ("x-forwarded-for", "via", "x-real-ip")
            for key in headers
        )
        has_proxy_header = any("proxy" in key.lower() for key in headers)

        if has_forwarded and has_proxy_header:
            return "transparent"
        if has_forwarded or has_proxy_header:
            return "anonymous"
        return "elite"
    except Exception:
        return "unknown"


def check_single_proxy(proxy_line: str, timeout: int) -> dict:
    """Check a single proxy for availability, speed, and anonymity."""
    proxy_info = parse_proxy_url(proxy_line)
    if not proxy_info:
        return None

    result = {
        "proxy": proxy_info["raw"],
        "status": "dead",
        "response_time_ms": None,
        "anonymity": "unknown",
        "external_ip": None,
        "checked_at": datetime.now(timezone.utc).isoformat(),
    }

    try:
        proxy_dict = build_proxy_dict(proxy_info)

        start = time.monotonic()
        resp = requests.get(
            JUDGE_URL,
            proxies=proxy_dict,
            timeout=timeout,
            headers={"User-Agent": "ProxyChecker/1.0"},
        )
        elapsed_ms = round((time.monotonic() - start) * 1000)

        if resp.status_code == 200:
            result["status"] = "alive"
            result["response_time_ms"] = elapsed_ms
            result["external_ip"] = resp.json().get("origin", "unknown")
            result["anonymity"] = detect_anonymity(proxy_dict, timeout)

    except requests.exceptions.ConnectTimeout:
        result["status"] = "timeout"
    except requests.exceptions.ProxyError:
        result["status"] = "proxy_error"
    except Exception as exc:
        result["status"] = f"error: {type(exc).__name__}"

    return result


def load_proxies(filepath: str) -> list[str]:
    """Load proxy list from a text file."""
    with open(filepath, "r") as f:
        lines = [line.strip() for line in f if line.strip() and not line.startswith("#")]
    return lines


def main():
    parser = argparse.ArgumentParser(
        description="Proxy Checker — Validate proxies for availability, speed, and anonymity."
    )
    parser.add_argument("--input", required=True, help="Path to proxy list file")
    parser.add_argument("--output", default="results.json", help="Output file (JSON)")
    parser.add_argument("--timeout", type=int, default=10, help="Timeout in seconds")
    parser.add_argument("--threads", type=int, default=20, help="Concurrent threads")
    args = parser.parse_args()

    proxies = load_proxies(args.input)
    print(f"Loaded {len(proxies)} proxies from {args.input}")
    print(f"Checking with {args.threads} threads, {args.timeout}s timeout...\n")

    results = []
    alive_count = 0

    with ThreadPoolExecutor(max_workers=args.threads) as executor:
        futures = {
            executor.submit(check_single_proxy, proxy, args.timeout): proxy
            for proxy in proxies
        }

        for i, future in enumerate(as_completed(futures), 1):
            result = future.result()
            if result is None:
                continue

            results.append(result)
            status_icon = "+" if result["status"] == "alive" else "-"
            latency = f"{result['response_time_ms']}ms" if result["response_time_ms"] else "N/A"

            if result["status"] == "alive":
                alive_count += 1

            print(f"[{status_icon}] {i}/{len(proxies)} | {result['proxy']} | "
                  f"{result['status']} | {latency} | {result['anonymity']}")

    with open(args.output, "w") as f:
        json.dump(results, f, indent=2, ensure_ascii=False)

    print(f"\nResults saved to {args.output}")
    print(f"Alive: {alive_count}/{len(proxies)} "
          f"({alive_count / len(proxies) * 100:.1f}%)" if proxies else "")

    if alive_count > 0:
        avg_latency = sum(
            r["response_time_ms"] for r in results if r["response_time_ms"]
        ) / alive_count
        print(f"Average latency: {avg_latency:.0f}ms")


if __name__ == "__main__":
    main()
