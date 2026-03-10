# Get your proxy credentials at https://proxyturk.com
"""
Proxy Latency Test — Measure response times and connection quality.

Usage:
    python latency_test.py --proxy http://user:pass@host:port --count 20
    python latency_test.py --proxy-list proxies.txt --count 10 --output results.json

Measures connection time, TTFB, total response time with statistical analysis.
"""

import argparse
import json
import statistics
import sys
import time
from datetime import datetime, timezone

import requests


DEFAULT_TARGET = "https://httpbin.org/ip"


def measure_single_request(proxy_url: str, target: str, timeout: int) -> dict:
    """Measure latency for a single request through proxy."""
    if "://" not in proxy_url:
        proxy_url = f"http://{proxy_url}"

    proxies = {"http": proxy_url, "https": proxy_url}

    try:
        start = time.monotonic()
        resp = requests.get(
            target,
            proxies=proxies,
            timeout=timeout,
            headers={"User-Agent": "ProxyLatencyTest/1.0"},
        )
        total_ms = round((time.monotonic() - start) * 1000, 2)

        return {
            "success": resp.status_code == 200,
            "status_code": resp.status_code,
            "total_ms": total_ms,
            "content_length": len(resp.content),
        }
    except requests.exceptions.ConnectTimeout:
        return {"success": False, "error": "connect_timeout", "total_ms": None}
    except requests.exceptions.ReadTimeout:
        return {"success": False, "error": "read_timeout", "total_ms": None}
    except requests.exceptions.ProxyError:
        return {"success": False, "error": "proxy_error", "total_ms": None}
    except Exception as exc:
        return {"success": False, "error": str(type(exc).__name__), "total_ms": None}


def calculate_stats(latencies: list[float]) -> dict:
    """Calculate statistical metrics from latency measurements."""
    if not latencies:
        return {}

    sorted_lat = sorted(latencies)
    p95_idx = int(len(sorted_lat) * 0.95)

    return {
        "min_ms": round(min(latencies), 2),
        "max_ms": round(max(latencies), 2),
        "avg_ms": round(statistics.mean(latencies), 2),
        "median_ms": round(statistics.median(latencies), 2),
        "p95_ms": round(sorted_lat[min(p95_idx, len(sorted_lat) - 1)], 2),
        "stddev_ms": round(statistics.stdev(latencies), 2) if len(latencies) > 1 else 0,
    }


def rate_proxy(avg_ms: float, loss_pct: float) -> str:
    """Rate proxy quality based on latency and loss."""
    if loss_pct > 20:
        return "BAD"
    if avg_ms > 1000 or loss_pct > 10:
        return "POOR"
    if avg_ms > 500 or loss_pct > 5:
        return "FAIR"
    if avg_ms > 200:
        return "GOOD"
    return "EXCELLENT"


def test_proxy(proxy_url: str, target: str, count: int, timeout: int, delay: float) -> dict:
    """Run a full latency test on a single proxy."""
    print(f"\nTesting: {proxy_url}")
    print(f"Target: {target} | Requests: {count} | Timeout: {timeout}s\n")

    measurements = []
    latencies = []

    for i in range(1, count + 1):
        result = measure_single_request(proxy_url, target, timeout)
        measurements.append(result)

        if result["success"]:
            latencies.append(result["total_ms"])
            print(f"  [{i}/{count}] {result['total_ms']:.1f}ms — OK")
        else:
            error = result.get("error", "unknown")
            print(f"  [{i}/{count}] FAILED — {error}")

        if i < count and delay > 0:
            time.sleep(delay)

    success_count = len(latencies)
    fail_count = count - success_count
    loss_pct = round((fail_count / count) * 100, 1) if count > 0 else 0

    stats = calculate_stats(latencies)
    rating = rate_proxy(stats.get("avg_ms", 9999), loss_pct)

    print(f"\n{'=' * 50}")
    print(f"Proxy: {proxy_url}")
    print(f"Requests: {count} | Success: {success_count} | Failed: {fail_count} | Loss: {loss_pct}%")

    if stats:
        print(f"\nLatency Statistics (ms):")
        print(f"  Min:     {stats['min_ms']}")
        print(f"  Max:     {stats['max_ms']}")
        print(f"  Avg:     {stats['avg_ms']}")
        print(f"  Median:  {stats['median_ms']}")
        print(f"  P95:     {stats['p95_ms']}")
        print(f"  StdDev:  {stats['stddev_ms']}")

    print(f"\nRating: {rating}")
    print(f"{'=' * 50}")

    return {
        "proxy": proxy_url,
        "target": target,
        "total_requests": count,
        "successful": success_count,
        "failed": fail_count,
        "loss_percent": loss_pct,
        "stats": stats,
        "rating": rating,
        "tested_at": datetime.now(timezone.utc).isoformat(),
    }


def load_proxy_list(filepath: str) -> list[str]:
    """Load proxies from a text file."""
    with open(filepath, "r") as f:
        return [line.strip() for line in f if line.strip() and not line.startswith("#")]


def main():
    parser = argparse.ArgumentParser(
        description="Proxy Latency Test — Measure response times and connection quality."
    )
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--proxy", help="Single proxy URL to test")
    group.add_argument("--proxy-list", help="File with proxy URLs")
    parser.add_argument("--count", type=int, default=10, help="Number of test requests")
    parser.add_argument("--timeout", type=int, default=15, help="Timeout in seconds")
    parser.add_argument("--target", default=DEFAULT_TARGET, help="Target URL")
    parser.add_argument("--output", help="Save results to JSON file")
    parser.add_argument("--delay", type=float, default=0.5, help="Delay between requests (seconds)")
    args = parser.parse_args()

    proxies = [args.proxy] if args.proxy else load_proxy_list(args.proxy_list)

    print(f"Proxy Latency Test")
    print(f"Proxies: {len(proxies)} | Requests each: {args.count}")

    all_results = []
    for proxy in proxies:
        result = test_proxy(proxy, args.target, args.count, args.timeout, args.delay)
        all_results.append(result)

    if len(all_results) > 1:
        print(f"\n{'=' * 60}")
        print("COMPARISON SUMMARY")
        print(f"{'=' * 60}")
        print(f"{'Proxy':<40} {'Avg(ms)':<10} {'P95(ms)':<10} {'Loss':<8} {'Rating'}")
        print("-" * 60)
        for r in sorted(all_results, key=lambda x: x["stats"].get("avg_ms", 9999)):
            avg = r["stats"].get("avg_ms", "N/A")
            p95 = r["stats"].get("p95_ms", "N/A")
            print(f"{r['proxy']:<40} {avg:<10} {p95:<10} {r['loss_percent']:<8} {r['rating']}")

    if args.output:
        with open(args.output, "w") as f:
            json.dump(all_results, f, indent=2, ensure_ascii=False)
        print(f"\nResults saved to {args.output}")


if __name__ == "__main__":
    main()
