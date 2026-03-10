# Proxy Setup Cheatsheet

> Quick-reference guide for configuring proxies across different platforms, tools, and programming languages.

> **Author:** [ProxyTurk](https://proxyturk.com) | **Last updated:** 2025

---

## Proxy Format

```
protocol://username:password@host:port
```

| Component | Example |
|-----------|---------|
| Protocol | `http`, `https`, `socks5` |
| Username | `user123` |
| Password | `pass456` |
| Host | `proxy.proxyturk.com` |
| Port | `8080` |
| Full URL | `http://user123:pass456@proxy.proxyturk.com:8080` |

---

## Environment Variables

Set these to enable system-wide proxy for most CLI tools:

```bash
export HTTP_PROXY="http://user:pass@host:port"
export HTTPS_PROXY="http://user:pass@host:port"
export NO_PROXY="localhost,127.0.0.1,.local"

# Lowercase versions also work
export http_proxy="http://user:pass@host:port"
export https_proxy="http://user:pass@host:port"
```

---

## cURL

```bash
# HTTP proxy
curl -x http://host:port https://httpbin.org/ip

# Authenticated proxy
curl -x http://user:pass@host:port https://httpbin.org/ip

# SOCKS5 proxy
curl --socks5-hostname user:pass@host:port https://httpbin.org/ip

# Using env variable
curl --proxy $HTTP_PROXY https://httpbin.org/ip

# Verbose mode (debug)
curl -v -x http://host:port https://httpbin.org/ip
```

---

## wget

```bash
# HTTP proxy
wget -e http_proxy=http://host:port https://example.com

# Authenticated
wget --proxy-user=user --proxy-password=pass \
     -e http_proxy=http://host:port https://example.com
```

---

## Python (requests)

```python
import requests

proxies = {
    "http": "http://user:pass@host:port",
    "https": "http://user:pass@host:port",
}
r = requests.get("https://httpbin.org/ip", proxies=proxies)
```

### SOCKS5

```python
proxies = {
    "http": "socks5://user:pass@host:port",
    "https": "socks5://user:pass@host:port",
}
```

---

## Node.js (axios)

```javascript
const { HttpsProxyAgent } = require("https-proxy-agent");
const axios = require("axios");

const agent = new HttpsProxyAgent("http://user:pass@host:port");
const res = await axios.get("https://httpbin.org/ip", { httpsAgent: agent });
```

---

## Go

```go
os.Setenv("HTTP_PROXY", "http://user:pass@host:port")

// or explicitly
proxyURL, _ := url.Parse("http://user:pass@host:port")
client := &http.Client{
    Transport: &http.Transport{Proxy: http.ProxyURL(proxyURL)},
}
```

---

## PHP (cURL)

```php
$ch = curl_init("https://httpbin.org/ip");
curl_setopt($ch, CURLOPT_PROXY, "host:port");
curl_setopt($ch, CURLOPT_PROXYUSERPWD, "user:pass");
curl_setopt($ch, CURLOPT_RETURNTRANSFER, true);
$response = curl_exec($ch);
```

---

## C# (HttpClient)

```csharp
var proxy = new WebProxy("http://host:port") {
    Credentials = new NetworkCredential("user", "pass")
};
var handler = new HttpClientHandler { Proxy = proxy };
var client = new HttpClient(handler);
```

---

## Browser Setup

### Chrome (command line)

```bash
google-chrome --proxy-server="http://host:port"

# SOCKS5
google-chrome --proxy-server="socks5://host:port"
```

### Firefox

1. Settings → General → Network Settings → Settings
2. Select "Manual proxy configuration"
3. Enter HTTP Proxy: `host` / Port: `port`
4. Check "Use this proxy server for all protocols"

---

## Selenium

```python
from selenium import webdriver

options = webdriver.ChromeOptions()
options.add_argument("--proxy-server=http://host:port")
driver = webdriver.Chrome(options=options)
```

---

## Puppeteer

```javascript
const browser = await puppeteer.launch({
    args: ["--proxy-server=http://host:port"],
});
```

---

## Playwright

```javascript
const browser = await chromium.launch({
    proxy: {
        server: "http://host:port",
        username: "user",
        password: "pass",
    },
});
```

---

## Scrapy

```python
# settings.py
DOWNLOADER_MIDDLEWARES = {
    "scrapy.downloadermiddlewares.httpproxy.HttpProxyMiddleware": 1,
}
HTTP_PROXY = "http://user:pass@host:port"
```

---

## Docker

```bash
docker run --env HTTP_PROXY="http://host:port" \
           --env HTTPS_PROXY="http://host:port" \
           your-image
```

Or in `~/.docker/config.json`:

```json
{
  "proxies": {
    "default": {
      "httpProxy": "http://host:port",
      "httpsProxy": "http://host:port",
      "noProxy": "localhost,127.0.0.1"
    }
  }
}
```

---

## Git

```bash
git config --global http.proxy http://user:pass@host:port
git config --global https.proxy http://user:pass@host:port

# Remove proxy
git config --global --unset http.proxy
git config --global --unset https.proxy
```

---

## npm / yarn

```bash
npm config set proxy http://user:pass@host:port
npm config set https-proxy http://user:pass@host:port

yarn config set proxy http://user:pass@host:port
yarn config set https-proxy http://user:pass@host:port
```

---

## pip

```bash
pip install package-name --proxy http://user:pass@host:port

# or set env
export PIP_PROXY="http://user:pass@host:port"
```

---

## SSH (SOCKS proxy via SSH tunnel)

```bash
# Create a SOCKS5 proxy on localhost:1080
ssh -D 1080 -N user@remote-server

# Use it
curl --socks5-hostname 127.0.0.1:1080 https://httpbin.org/ip
```

---

## Quick Proxy Test

Verify your proxy is working:

```bash
# Check your IP through proxy
curl -x http://user:pass@host:port https://httpbin.org/ip

# Check headers (anonymity test)
curl -x http://user:pass@host:port https://httpbin.org/headers

# Measure latency
time curl -x http://user:pass@host:port -o /dev/null -s https://httpbin.org/ip
```

---

> Need reliable proxies? Get ISP proxies with 5-15ms latency at [ProxyTurk](https://proxyturk.com)
