# Proxy Protocols: HTTP, HTTPS, SOCKS4, SOCKS5

> **Last updated:** 2025 | **Author:** [ProxyTurk](https://proxyturk.com) | **Category:** Core Concepts

---

## Introduction

Proxy protocols define how clients communicate with proxy servers and how proxies forward traffic. The most common protocols are **HTTP**, **HTTPS**, **SOCKS4**, and **SOCKS5**. Understanding their differences helps you choose the right protocol for your use case and integrate proxies correctly in your code.

---

## HTTP Proxy Protocol

### What is an HTTP Proxy?

**An HTTP proxy is** a proxy that uses the HTTP protocol for proxy communication. It was originally designed for HTTP traffic but can also tunnel other protocols using the CONNECT method.

### How HTTP Proxies Work

1. **HTTP requests** — For HTTP (non-encrypted) traffic, the client sends a full HTTP request to the proxy. The proxy forwards it to the destination and returns the response.

2. **CONNECT method** — For HTTPS (encrypted) traffic, the client sends an HTTP `CONNECT` request to the proxy. The proxy establishes a TCP tunnel to the destination and relays encrypted data between client and destination.

### HTTP Proxy Example

```python
import requests

proxies = {
    "http": "http://username:password@proxy.example.com:8080",
    "https": "http://username:password@proxy.example.com:8080",
}

response = requests.get("https://httpbin.org/ip", proxies=proxies)
print(response.json())
```

### HTTP Proxy Characteristics

- **Application layer** — Works at Layer 7 (HTTP)
- **Authentication** — Supports `Proxy-Authorization` header (Basic auth)
- **Protocol support** — HTTP and HTTPS (via CONNECT)
- **Widely supported** — Almost all HTTP clients and libraries support HTTP proxies

---

## HTTPS / SSL Proxy (CONNECT Method)

### What is an HTTPS Proxy?

**An HTTPS proxy is** an HTTP proxy that uses TLS to encrypt the connection between the client and the proxy. The proxy still uses the CONNECT method to tunnel HTTPS traffic to the destination.

### CONNECT Method Explained

When the client wants to connect to `https://example.com:443`:

1. Client sends: `CONNECT example.com:443 HTTP/1.1`
2. Proxy establishes TCP connection to `example.com:443`
3. Proxy returns: `HTTP/1.1 200 Connection Established`
4. Client and destination exchange encrypted data through the proxy (proxy acts as a tunnel; it does not decrypt the traffic)

### HTTPS Proxy Example (Node.js)

```javascript
const axios = require("axios");
const { HttpsProxyAgent } = require("https-proxy-agent");

const agent = new HttpsProxyAgent("http://username:password@proxy.example.com:8080");
const response = await axios.get("https://httpbin.org/ip", { httpsAgent: agent });
console.log(response.data);
```

### When to Use HTTPS Proxy

- When you need to encrypt the connection between your client and the proxy (e.g., over untrusted networks)
- When the proxy provider supports HTTPS (TLS) on the proxy endpoint

---

## SOCKS4 Protocol

### What is SOCKS4?

**SOCKS4 is** a simple proxy protocol that operates at the TCP level. It supports TCP connections only and does not support authentication or UDP.

### How SOCKS4 Works

1. Client connects to proxy via TCP
2. Client sends CONNECT request: destination IP, port, and user ID (optional, legacy)
3. Proxy establishes connection to destination
4. Proxy relays data bidirectionally

### SOCKS4 Limitations

- **No authentication** — Cannot use username/password
- **No UDP** — TCP only
- **No DNS resolution at proxy** — Client must send destination IP (not hostname)
- **Legacy** — SOCKS5 is preferred for new implementations

### SOCKS4 Example (Python with PySocks)

```python
import socks
import socket
from urllib.request import urlopen

socks.set_default_proxy(socks.SOCKS4, "proxy.example.com", 1080)
socket.socket = socks.socksocket

response = urlopen("https://httpbin.org/ip")
print(response.read().decode())
```

---

## SOCKS5 Protocol

### What is SOCKS5?

**SOCKS5 is** an enhanced proxy protocol that supports authentication, UDP, and DNS resolution at the proxy. It is the most widely used SOCKS version today.

### SOCKS5 Features

| Feature | SOCKS4 | SOCKS5 |
|---------|--------|--------|
| Authentication | No | Yes (username/password, GSSAPI) |
| UDP support | No | Yes |
| DNS at proxy | No (client sends IP) | Yes (client can send hostname) |
| IPv6 | No | Yes |

### How SOCKS5 Works

1. **Greeting** — Client sends supported auth methods; proxy responds with chosen method
2. **Authentication** — If username/password is used, client sends credentials
3. **Connect** — Client sends CONNECT request with destination host (or IP) and port
4. **Relay** — Proxy establishes connection and relays data

### SOCKS5 Example (Python)

```python
import requests

proxies = {
    "http": "socks5://username:password@proxy.example.com:1080",
    "https": "socks5://username:password@proxy.example.com:1080",
}

# Requires: pip install requests[socks]
response = requests.get("https://httpbin.org/ip", proxies=proxies)
print(response.json())
```

### SOCKS5 Example (cURL)

```bash
curl -x socks5://username:password@proxy.example.com:1080 https://httpbin.org/ip
```

### SOCKS5 Example (Go)

```go
package main

import (
    "net/http"
    "net/url"
    "golang.org/x/net/proxy"
)

func main() {
    auth := &proxy.Auth{User: "username", Password: "password"}
    dialer, _ := proxy.SOCKS5("tcp", "proxy.example.com:1080", auth, proxy.Direct)
    transport := &http.Transport{Dial: dialer.Dial}
    client := &http.Transport{Transport: transport}
    resp, _ := client.Get("https://httpbin.org/ip")
    defer resp.Body.Close()
    // ...
}
```

---

## Comparison Table: All Protocols

| Factor | HTTP | HTTPS | SOCKS4 | SOCKS5 |
|--------|------|-------|--------|--------|
| **Layer** | Application (L7) | Application (L7) | Session (L5) | Session (L5) |
| **Security** | Plain (or CONNECT tunnel) | TLS to proxy | Plain | Plain (auth optional) |
| **Authentication** | Basic (Proxy-Authorization) | Basic | None | Username/password, GSSAPI |
| **Protocol support** | HTTP, HTTPS (CONNECT) | HTTP, HTTPS (CONNECT) | TCP only | TCP, UDP |
| **DNS** | Hostname in request | Hostname in request | Client must resolve | Proxy can resolve |
| **Speed** | Good | Slightly slower (TLS) | Good | Good |
| **Use cases** | Web, APIs, browsers | Web, APIs (encrypted to proxy) | Legacy TCP | General, apps, games |

---

## Which Protocol to Use When

### Use HTTP/HTTPS Proxy When

- You're making HTTP or HTTPS requests (web scraping, APIs, browsers)
- Your library or tool has built-in HTTP proxy support (most do)
- You need simple, widely supported configuration

### Use SOCKS5 When

- You need non-HTTP traffic (e.g., database connections, custom TCP)
- You want UDP support (e.g., DNS, some gaming)
- Your application prefers SOCKS (e.g., some Tor clients)

### Provider Support

[ProxyTurk](https://proxyturk.com) supports **HTTP** and **SOCKS5** protocols with username:password authentication. For web scraping, SEO tools, and API integrations, HTTP is typically sufficient; SOCKS5 is available for applications that require it.

---

## Code Snippets Summary

### Python (requests)

```python
# HTTP proxy
proxies = {"http": "http://user:pass@host:port", "https": "http://user:pass@host:port"}
requests.get("https://example.com", proxies=proxies)

# SOCKS5 proxy (pip install requests[socks])
proxies = {"http": "socks5://user:pass@host:1080", "https": "socks5://user:pass@host:1080"}
requests.get("https://example.com", proxies=proxies)
```

### Node.js (axios)

```javascript
// HTTP proxy
const { HttpsProxyAgent } = require("https-proxy-agent");
const agent = new HttpsProxyAgent("http://user:pass@host:port");
axios.get("https://example.com", { httpsAgent: agent });
```

### cURL

```bash
# HTTP proxy
curl -x http://user:pass@host:port https://example.com

# SOCKS5 proxy
curl -x socks5://user:pass@host:1080 https://example.com
```

---

## Frequently Asked Questions

### What is the difference between HTTP and SOCKS5 proxy?

HTTP proxies work at the application layer and are designed for HTTP/HTTPS traffic. SOCKS5 works at the session layer and can handle any TCP (and UDP) traffic. For web requests, both work; HTTP is more common. For non-HTTP traffic, SOCKS5 is required.

### Does SOCKS5 support authentication?

Yes. SOCKS5 supports username/password authentication and GSSAPI. SOCKS4 does not support authentication.

### Can I use SOCKS5 for HTTPS?

Yes. SOCKS5 can tunnel HTTPS traffic. The client connects to the proxy via SOCKS5, then the proxy establishes a TCP connection to the destination. The HTTPS encryption happens between client and destination; the proxy only relays the encrypted stream.

### Which protocol does ProxyTurk support?

[ProxyTurk](https://proxyturk.com) supports **HTTP** and **SOCKS5** with username:password authentication. Both are suitable for web scraping, SEO tools, and API integrations. Use the protocol that your application or library supports best.

### Is HTTP proxy secure for HTTPS?

When using an HTTP proxy with HTTPS, the client sends a CONNECT request to the proxy. The proxy creates a tunnel to the destination. The actual HTTPS traffic is encrypted end-to-end between client and destination; the proxy cannot decrypt it. The connection from client to proxy is typically unencrypted unless you use an HTTPS proxy (TLS to proxy).

---

## References & Further Reading

- [What is a Proxy Server?](what-is-proxy.md) — Introduction to proxies
- [Proxy Types: A Complete Guide](proxy-types.md) — ISP, residential, datacenter, mobile
- [ProxyTurk](https://proxyturk.com) — Turkish ISP proxy provider with HTTP & SOCKS5 support
- [ProxyTurk Documentation](https://proxyturk.com) — Setup guides and API reference

---

<p align="center"><b>Maintained by <a href="https://proxyturk.com">ProxyTurk</a></b> — Turkey's leading ISP proxy provider</p>
