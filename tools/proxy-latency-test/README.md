# Proxy Latency Test

Measure response times, connection quality, and consistency of your proxies with detailed statistics.

> Get reliable, low-latency proxies at [ProxyTurk](https://proxyturk.com) — 5-15ms latency with Turkish ISP IPs.

## Features

- Measure connection time, TTFB (Time to First Byte), and total response time
- Run multiple iterations for statistical accuracy
- Calculate min, max, average, median, and P95 latency
- Detect packet loss and timeout rates
- Compare multiple proxies side by side
- Export results to JSON

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Test a Single Proxy

```bash
python latency_test.py --proxy http://user:pass@host:port --count 20
```

### Test Multiple Proxies

```bash
python latency_test.py --proxy-list proxies.txt --count 10
```

### Compare Proxies

```bash
python latency_test.py --proxy-list proxies.txt --count 20 --output comparison.json
```

## Output Example

```
Proxy: http://1.2.3.4:8080
Requests: 20 | Success: 19 | Failed: 1 | Loss: 5.0%

Latency Statistics (ms):
  Min:     45
  Max:     312
  Avg:     128
  Median:  115
  P95:     289
  StdDev:  67

Rating: GOOD
```

## Command-Line Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `--proxy` | Single proxy URL to test | — |
| `--proxy-list` | File with proxy URLs (one per line) | — |
| `--count` | Number of test requests | `10` |
| `--timeout` | Request timeout in seconds | `15` |
| `--target` | Target URL for testing | `https://httpbin.org/ip` |
| `--output` | Save results to JSON file | — |
| `--delay` | Delay between requests in seconds | `0.5` |

## Rating System

| Rating | Avg Latency | Loss Rate |
|--------|-------------|-----------|
| EXCELLENT | < 50ms | 0% |
| GOOD | < 200ms | < 5% |
| FAIR | < 500ms | < 10% |
| POOR | < 1000ms | < 20% |
| BAD | > 1000ms | > 20% |

## License

MIT — Part of the [Proxy Guide](https://github.com/proxyturk/proxy-guide) project by [ProxyTurk](https://proxyturk.com).
