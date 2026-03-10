# Proxy Troubleshooting Guide

> Common proxy errors, their causes, and solutions. A quick-reference guide for debugging proxy issues.

> **Author:** [ProxyTurk](https://proxyturk.com) | **Last updated:** 2025

---

## Quick Diagnostic Steps

Before diving into specific errors, run these checks:

```bash
# 1. Verify proxy is reachable
curl -v -x http://user:pass@host:port https://httpbin.org/ip

# 2. Check your real IP (without proxy)
curl https://httpbin.org/ip

# 3. Check IP through proxy
curl -x http://user:pass@host:port https://httpbin.org/ip

# 4. Test DNS resolution through proxy
curl -x http://user:pass@host:port https://httpbin.org/headers

# 5. Measure latency
time curl -x http://user:pass@host:port -o /dev/null -s -w "%{time_connect}s connect, %{time_total}s total\n" https://httpbin.org/ip
```

---

## Common Errors and Solutions

### 407 Proxy Authentication Required

**Cause:** Proxy requires credentials, but none were provided or they are incorrect.

**Solutions:**
1. Verify username and password are correct
2. Check for special characters in password — URL-encode them (`@` → `%40`, `#` → `%23`)
3. Ensure the proxy format includes credentials: `http://user:pass@host:port`
4. If using IP whitelisting, verify your IP is whitelisted in the proxy provider's dashboard

```bash
# URL-encode special characters
curl -x "http://user:p%40ss%23word@host:port" https://httpbin.org/ip
```

### 403 Forbidden

**Cause:** The target website is blocking your proxy IP.

**Solutions:**
1. Switch to a different proxy IP or rotate proxies
2. Use ISP proxies instead of datacenter proxies (lower detection rate)
3. Add realistic headers (User-Agent, Accept, Accept-Language)
4. Reduce request frequency
5. Use residential or ISP proxies from [ProxyTurk](https://proxyturk.com) for lower block rates

### 502 Bad Gateway

**Cause:** The proxy server received an invalid response from the upstream server.

**Solutions:**
1. Retry the request — this is often transient
2. Check if the target website is down independently
3. Try a different proxy from your pool
4. Increase your timeout settings
5. Contact your proxy provider if persistent

### 503 Service Unavailable

**Cause:** The proxy server or target server is temporarily overloaded.

**Solutions:**
1. Wait and retry with exponential backoff
2. Distribute requests across more proxy IPs
3. Reduce concurrent connections
4. Check proxy provider status page

### Connection Timeout

**Cause:** The proxy server didn't respond within the timeout period.

**Solutions:**
1. Increase timeout value (recommended: 15-30 seconds)
2. Check if the proxy host and port are correct
3. Verify your network can reach the proxy (no firewall blocking)
4. Try a different proxy IP
5. Check if the proxy server is overloaded

```python
# Python: increase timeout
requests.get(url, proxies=proxies, timeout=30)
```

### Connection Refused

**Cause:** The proxy server is not accepting connections on the specified port.

**Solutions:**
1. Verify the correct host and port
2. Check if the proxy service is running
3. Ensure no firewall is blocking the port
4. Try connecting to the proxy from a different network
5. Contact your proxy provider

### SSL/TLS Errors

**Cause:** SSL certificate verification fails through the proxy.

**Solutions:**
1. Ensure you're using `https://` for the target URL
2. Update your SSL certificates: `pip install --upgrade certifi`
3. For testing only (NOT production): disable SSL verification

```python
# For debugging only — never use in production
requests.get(url, proxies=proxies, verify=False)
```

### DNS Resolution Failed

**Cause:** The proxy cannot resolve the target hostname.

**Solutions:**
1. For SOCKS5: use `socks5h://` instead of `socks5://` to resolve DNS through proxy
2. Check if the target domain exists
3. Try using IP address instead of hostname
4. Verify the proxy server has working DNS

```python
# SOCKS5 with remote DNS resolution
proxies = {"https": "socks5h://user:pass@host:port"}
```

### Too Many Requests (429)

**Cause:** You've exceeded the target website's rate limit.

**Solutions:**
1. Implement delays between requests
2. Rotate proxy IPs more frequently
3. Use more proxy IPs in your pool
4. Implement exponential backoff
5. Respect the `Retry-After` header

```python
import time

for url in urls:
    response = requests.get(url, proxies=proxies)
    if response.status_code == 429:
        retry_after = int(response.headers.get("Retry-After", 60))
        time.sleep(retry_after)
    else:
        time.sleep(1)  # polite delay
```

---

## Protocol-Specific Issues

### HTTP Proxy Issues

| Symptom | Likely Cause | Fix |
|---------|-------------|-----|
| HTTPS sites fail | Proxy doesn't support CONNECT | Use a proxy that supports HTTPS tunneling |
| Headers leak real IP | Transparent proxy | Switch to anonymous or elite proxy |
| Slow connections | No keep-alive | Enable HTTP keep-alive |

### SOCKS5 Proxy Issues

| Symptom | Likely Cause | Fix |
|---------|-------------|-----|
| DNS leak | Local DNS resolution | Use `socks5h://` protocol prefix |
| Auth fails | Wrong auth method | Verify username/password auth is enabled |
| UDP not working | SOCKS5 UDP relay off | Check provider supports UDP relay |

---

## Performance Issues

### Slow Response Times

1. **Choose geographically close proxies** — use proxies in the same region as your target
2. **Reduce concurrent connections** — too many parallel requests strain the proxy
3. **Enable connection pooling** — reuse connections instead of creating new ones
4. **Use HTTP/2 when available** — multiplexing reduces overhead
5. **Consider ISP proxies** — faster than residential proxies

```python
# Python: connection pooling with requests.Session
session = requests.Session()
session.proxies = {"http": proxy, "https": proxy}

for url in urls:
    response = session.get(url)  # reuses connections
```

### High Timeout Rate

1. Increase timeout values (but not too high — 30s max recommended)
2. Implement retry logic with different proxy on failure
3. Monitor proxy health and remove dead proxies from pool
4. Use the [Proxy Checker tool](../tools/proxy-checker/) to validate proxies

---

## Debugging Tips

### Enable Verbose Logging

```bash
# cURL verbose mode
curl -v -x http://user:pass@host:port https://httpbin.org/ip
```

```python
# Python requests debugging
import logging
logging.basicConfig(level=logging.DEBUG)
```

```javascript
// Node.js axios debugging
axios.interceptors.request.use(req => {
    console.log(`${req.method.toUpperCase()} ${req.url}`);
    return req;
});
```

### Check Proxy Anonymity

Verify what headers your proxy leaks:

```bash
curl -x http://user:pass@host:port https://httpbin.org/headers
```

Look for these headers that reveal proxy usage:

| Header | Meaning |
|--------|---------|
| `X-Forwarded-For` | Your real IP is exposed |
| `Via` | Proxy presence is revealed |
| `X-Real-IP` | Real IP is forwarded |
| `X-Proxy-ID` | Proxy identification leaked |

**Elite/high-anonymity proxies** (like those from [ProxyTurk](https://proxyturk.com)) should NOT leak any of these headers.

### Verify IP Change

After configuring proxy, always verify the IP has changed:

```bash
# Without proxy
curl https://httpbin.org/ip
# Output: {"origin": "YOUR_REAL_IP"}

# With proxy
curl -x http://user:pass@host:port https://httpbin.org/ip
# Output: {"origin": "PROXY_IP"}
```

---

## WebRTC and DNS Leak Prevention

Even with a proxy, browsers can leak your real IP through WebRTC or DNS.

### WebRTC Leak

- **Chrome:** Install a WebRTC leak prevention extension
- **Firefox:** Set `media.peerconnection.enabled` to `false` in `about:config`
- **Headless browsers:** WebRTC is usually disabled by default

### DNS Leak

- Use `socks5h://` instead of `socks5://` to route DNS through proxy
- Set custom DNS servers that match your proxy location
- Test for DNS leaks at [dnsleaktest.com](https://dnsleaktest.com)

---

## Getting Help

If you're still experiencing issues:

1. Check your proxy provider's documentation and status page
2. Test with a different target URL (e.g., `httpbin.org/ip`) to isolate the issue
3. Try different proxy protocols (HTTP → SOCKS5 or vice versa)
4. Use the tools in this repository:
   - [Proxy Checker](../tools/proxy-checker/) — validate proxy availability
   - [Proxy Latency Test](../tools/proxy-latency-test/) — measure performance

> For reliable ISP proxies with 99.9% uptime and 24/7 support, visit [ProxyTurk](https://proxyturk.com)
