# Proxy Checker

A fast, multi-threaded proxy checker that validates proxies for availability, speed, and anonymity level.

> Get reliable proxies to test with at [ProxyTurk](https://proxyturk.com)

## Features

- Check HTTP, HTTPS, and SOCKS5 proxies
- Multi-threaded for high performance (default: 20 threads)
- Measure response time (latency)
- Detect anonymity level (Transparent, Anonymous, Elite)
- Export results to JSON or CSV
- Support for authenticated proxies
- Configurable timeout

## Installation

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

```bash
python checker.py --input proxies.txt
```

### With Options

```bash
python checker.py --input proxies.txt --output results.json --timeout 10 --threads 30
```

### Input Format

The `proxies.txt` file should contain one proxy per line:

```
http://host:port
http://username:password@host:port
socks5://host:port
socks5://username:password@host:port
```

### Output

The tool outputs a JSON file with results:

```json
[
  {
    "proxy": "http://1.2.3.4:8080",
    "status": "alive",
    "response_time_ms": 245,
    "anonymity": "elite",
    "country": "TR",
    "checked_at": "2025-01-15T10:30:00Z"
  }
]
```

## Command-Line Arguments

| Argument | Description | Default |
|----------|-------------|---------|
| `--input` | Path to proxy list file | Required |
| `--output` | Output file path (JSON) | `results.json` |
| `--timeout` | Connection timeout in seconds | `10` |
| `--threads` | Number of concurrent threads | `20` |
| `--type` | Force proxy type: `http`, `socks5` | Auto-detect |

## License

MIT — Part of the [Proxy Guide](https://github.com/proxyturk/proxy-guide) project by [ProxyTurk](https://proxyturk.com).
