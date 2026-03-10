# Proxy Glossary: 50+ Terms Explained

> **Last updated:** 2025 | **Author:** [ProxyTurk](https://proxyturk.com) | **Category:** Reference

---

## Introduction

This glossary provides clear, concise definitions for 50+ terms commonly used in the proxy, networking, and web scraping domains. Each term includes a definition and brief technical context. Use this as a reference when evaluating proxy providers, configuring systems, or understanding documentation.

---

## A

### Anonymous Proxy

**Anonymous proxy** is a proxy that hides the client's real IP address from the destination server. The server sees the proxy's IP instead of the client's, but may still detect that the request came through a proxy (e.g., via headers). Contrast with **Elite Proxy**, which provides stronger anonymity.

### API Gateway

**API Gateway** refers to a server or service that acts as an entry point for API requests, often handling authentication, rate limiting, routing, and sometimes proxying requests to backend services. In proxy contexts, some providers expose proxy access via an API gateway for programmatic use.

### ASN (Autonomous System Number)

**ASN** is a unique identifier assigned to an Autonomous System (AS)—a network or group of networks under a single administrative entity (e.g., an ISP). ASNs help identify the origin of IP addresses and are used for routing, geo-targeting, and proxy selection (e.g., choosing proxies from a specific ISP's ASN).

---

## B

### Backconnect Proxy

**Backconnect proxy** is a proxy configuration where a single endpoint (host:port) automatically rotates through a pool of backend proxies. The client connects to one address, and the provider handles rotation internally—simplifying integration for applications that cannot manage rotation themselves.

### Bandwidth

**Bandwidth** refers to the maximum rate of data transfer over a network connection, typically measured in bits per second (bps) or megabits per second (Mbps). In proxy contexts, providers often limit or meter bandwidth as part of pricing and fair-use policies.

---

## C

### CAPTCHA

**CAPTCHA** is a challenge-response test designed to distinguish humans from bots (e.g., "select all images with traffic lights"). Websites use CAPTCHAs to block automated access. Proxies with low-quality or overused IPs may trigger CAPTCHAs more often; residential and ISP proxies typically trigger fewer CAPTCHAs than datacenter proxies.

### CIDR

**CIDR (Classless Inter-Domain Routing)** is a notation for specifying IP address ranges and subnet masks (e.g., `192.168.1.0/24`). It defines which IPs belong to a network block. Proxy providers use CIDR to describe their IP ranges and for IP whitelisting.

### Connection Pooling

**Connection pooling** is a technique where multiple requests reuse a pool of persistent connections to a proxy or target server, rather than opening a new connection per request. It reduces overhead and improves throughput for high-volume scraping or API usage.

---

## D

### Datacenter Proxy

**Datacenter proxy** is a proxy that uses IP addresses assigned to datacenter or cloud infrastructure (e.g., AWS, OVH, DigitalOcean). These IPs are fast and cheap but are often flagged or blocked by websites because they are easily identified as non-residential. Best for low-sensitivity use cases.

### DDoS Protection

**DDoS protection** refers to measures that mitigate Distributed Denial of Service attacks—flooding a target with traffic to overwhelm it. Proxy providers may offer DDoS protection for their infrastructure, and some use proxies as part of DDoS mitigation (e.g., absorbing attack traffic).

### DNS Leak

**DNS leak** occurs when DNS queries bypass the proxy or VPN and are sent directly to the user's ISP or default DNS resolver, revealing the user's real location or identity. Proper proxy configuration should route DNS through the proxy to prevent leaks.

### DNS Resolution

**DNS resolution** is the process of translating a domain name (e.g., `example.com`) into an IP address. Proxies can perform DNS resolution on behalf of the client (remote DNS) or pass through the client's DNS (local DNS). Remote DNS can improve anonymity and avoid DNS leaks.

---

## E

### Elite Proxy

**Elite proxy** is a high-anonymity proxy that does not reveal proxy-related headers (e.g., `X-Forwarded-For`, `Via`) to the destination server. The server cannot easily tell that the request came through a proxy. Also called "high-anonymity" or "level 1" proxy.

---

## F

### Fingerprinting

**Fingerprinting** is the practice of collecting browser or device characteristics (e.g., screen size, fonts, canvas hash) to uniquely identify users across sessions. Websites use fingerprinting to detect bots or track users. Proxies alone do not prevent fingerprinting; browser configuration and anti-detect tools may be needed.

### Forward Proxy

**Forward proxy** is a proxy that sits between clients and the internet. Clients send requests to the proxy, which forwards them to the target server. The proxy acts on behalf of the client. This is the most common type of proxy used for web scraping, ad verification, and geo-targeting.

---

## G

### Geo-blocking

**Geo-blocking** is the practice of restricting access to content or services based on the user's geographic location (typically inferred from IP address). Proxies can bypass geo-blocking by presenting an IP from an allowed region.

### Geo-targeting

**Geo-targeting** is the practice of delivering content or ads tailored to a user's geographic location. Proxies enable geo-targeting by allowing requests to appear as if they originate from a specific region—useful for ad verification, market research, and localized testing.

---

## H

### HAProxy

**HAProxy** is a popular open-source load balancer and reverse proxy. It is used to distribute traffic across multiple backend servers, handle SSL termination, and improve reliability. Often used in infrastructure rather than for outbound web scraping.

### HTTP Proxy

**HTTP proxy** is a proxy that handles HTTP (and optionally HTTPS via CONNECT) traffic. It interprets HTTP requests and can modify headers, cache responses, or forward requests. The most common protocol for web proxies.

### HTTPS Proxy

**HTTPS proxy** typically refers to a proxy that supports HTTPS traffic. The proxy establishes an encrypted tunnel (via HTTP CONNECT) to the target; the actual HTTPS traffic is end-to-end encrypted between client and server, so the proxy cannot inspect the payload.

---

## I

### IP Address

**IP address** is a unique identifier assigned to a device on a network, used for routing traffic. IPv4 addresses are 32-bit (e.g., `192.168.1.1`); IPv6 addresses are 128-bit (e.g., `2001:db8::1`). Proxies present their IP to the destination instead of the client's.

### IP Rotation

**IP rotation** is the practice of changing the outgoing IP address for requests—either per request, per session, or on a schedule. It distributes traffic across many IPs to avoid rate limits and blocks. Often implemented via proxy pools or backconnect proxies.

### IP Whitelisting

**IP whitelisting** is a security mechanism where only specified IP addresses are allowed to access a service. Some proxy providers require IP whitelisting for authentication: the user registers their server's IP, and only that IP can use the proxy.

### ISP Proxy

**ISP proxy** is a proxy that uses IP addresses assigned by real Internet Service Providers (e.g., Turk Telekom, Vodafone). These IPs are hosted on datacenter infrastructure but belong to real ISP blocks, offering a balance of speed, trust, and cost. Ideal for ad verification, SEO monitoring, and e-commerce scraping. [ProxyTurk](https://proxyturk.com) specializes in Turkish ISP proxies.

### IPv4

**IPv4** is the fourth version of the Internet Protocol, using 32-bit addresses (e.g., `192.168.1.1`). IPv4 is widely used but address space is scarce. Most proxies and websites still primarily use IPv4.

### IPv6

**IPv6** is the sixth version of the Internet Protocol, using 128-bit addresses (e.g., `2001:db8::1`). IPv6 provides a much larger address space. Google and many modern services support IPv6 natively; some proxy providers offer IPv6 proxies for additional IP diversity.

---

## L

### Latency

**Latency** is the delay between sending a request and receiving a response, typically measured in milliseconds (ms). Lower latency means faster responses. Proxy latency depends on the proxy's location relative to the client and target server.

### Load Balancer

**Load balancer** is a device or service that distributes incoming traffic across multiple servers to improve performance and reliability. Proxies can act as load balancers; reverse proxies like Nginx and HAProxy are commonly used for this purpose.

---

## M

### Mobile Proxy

**Mobile proxy** is a proxy that uses IP addresses assigned to mobile carriers (e.g., 4G/5G networks). These IPs are highly trusted by websites because they come from real mobile users. Mobile proxies are often used for social media, ad verification, and high-sensitivity scraping.

---

## N

### NAT (Network Address Translation)

**NAT** is a technique that maps private IP addresses to a public IP address when traffic crosses a network boundary. Many users behind a router share one public IP. NAT is related to how residential proxies aggregate traffic from many users.

### Nginx

**Nginx** is a popular open-source web server, reverse proxy, and load balancer. It is used to serve websites, proxy requests to backend applications, and handle SSL termination. Commonly used for reverse proxy scenarios rather than outbound scraping.

---

## P

### Proxy Authentication

**Proxy authentication** is the process of verifying identity before allowing proxy access. Common methods include username/password (sent in the `Proxy-Authorization` header) and IP whitelisting. Prevents unauthorized use of paid proxy services.

### Proxy Chain

**Proxy chain** is a configuration where traffic passes through multiple proxies in sequence (Client → Proxy1 → Proxy2 → Target). Used for additional anonymity or to combine different proxy types, but adds latency and complexity.

### Proxy Pool

**Proxy pool** is a collection of proxy servers or IPs available for use. Applications select from the pool (e.g., via rotation) to distribute requests. Pool size and quality affect scalability and success rates.

### Proxy Rotation

**Proxy rotation** is the practice of switching between different proxies for successive requests. It can be random, round-robin, or based on rules (e.g., geo, load). Reduces the chance of any single IP being blocked or rate-limited.

---

## R

### Rate Limiting

**Rate limiting** is the practice of restricting the number of requests a client can make in a given time window. Websites use rate limiting to prevent abuse. Proxy rotation helps distribute requests so that no single IP exceeds limits.

### Residential Proxy

**Residential proxy** is a proxy that uses IP addresses assigned by ISPs to real residential users (home connections). These IPs are highly trusted and rarely blocked but are typically slower and more expensive than datacenter or ISP proxies.

### Reverse Proxy

**Reverse proxy** is a proxy that sits in front of servers and receives requests on their behalf. Clients connect to the reverse proxy, which forwards requests to backend servers. Used for load balancing, SSL termination, caching, and security. Contrast with **Forward Proxy**, which represents clients.

---

## S

### Session

**Session** is a period of interaction between a client and a server, often identified by a session ID or cookie. In proxy contexts, a "sticky session" means the same proxy IP is used for the duration of a session—important for multi-step flows (e.g., login, checkout).

### SOCKS4

**SOCKS4** is a simple proxy protocol that supports TCP connections. It does not support authentication or UDP. Largely superseded by SOCKS5.

### SOCKS5

**SOCKS5** is an enhanced proxy protocol that supports TCP and UDP, authentication, and IPv6. It is widely used for general-purpose proxying and is supported by most proxy providers and clients.

### SSL/TLS

**SSL/TLS** are cryptographic protocols that provide secure, encrypted communication over the internet. HTTPS uses TLS to encrypt traffic between client and server. Proxies can terminate SSL (decrypt and re-encrypt) or tunnel it (CONNECT method) without inspecting content.

### Sticky Session

**Sticky session** is a proxy configuration where the same IP is used for multiple requests within a session (e.g., 10 minutes or until the connection closes). Essential for workflows that require consistent identity (e.g., logged-in state, shopping cart).

### Subnet

**Subnet** is a logical subdivision of an IP network, typically defined by a CIDR block. Proxy providers often organize IPs by subnet; having IPs across many subnets can improve distribution and reduce correlation.

---

## T

### Throughput

**Throughput** is the actual rate of successful data transfer over a connection, measured in bits per second or requests per second. It can be limited by bandwidth, latency, or server capacity. Proxy throughput affects scraping speed.

### Transparent Proxy

**Transparent proxy** is a proxy that intercepts traffic without requiring client configuration. The client is unaware of the proxy; traffic is redirected at the network level. Often used in corporate or ISP environments for caching or filtering.

### Tunnel

**Tunnel** is an encapsulated connection that carries traffic through an intermediate network. HTTP CONNECT creates a tunnel through an HTTP proxy for HTTPS traffic. VPNs also create tunnels. Proxies use tunneling to pass encrypted traffic without decrypting it.

---

## U

### Uptime

**Uptime** is the percentage of time a service is operational and available. Proxy providers typically guarantee high uptime (e.g., 99.9%). Low uptime can cause failed requests and require retry logic.

### User-Agent

**User-Agent** is an HTTP header that identifies the client software (e.g., browser, bot). Websites use it for analytics and bot detection. When using proxies, setting a realistic User-Agent (e.g., matching a real browser) can reduce detection.

---

## V

### VPN

**VPN (Virtual Private Network)** is a technology that creates an encrypted tunnel between the client and a VPN server, routing all traffic through it. VPNs provide privacy and can change the apparent IP, but they are not designed for high-volume rotation or scraping; proxies are often better suited for those use cases.

---

## W

### WebRTC Leak

**WebRTC leak** occurs when WebRTC (used for real-time communication in browsers) reveals the user's real IP address even when using a proxy or VPN. Browsers can leak local IPs through WebRTC; disabling WebRTC or using leak prevention extensions can mitigate this.

### X-Forwarded-For

**X-Forwarded-For** is an HTTP header that proxies add to indicate the original client's IP address. It is used when requests pass through one or more proxies. Transparent and anonymous proxies may omit or modify this header to protect client identity.

---

## Where to Get Reliable Proxies

Choosing a proxy provider depends on your use case: geo-targeting, ad verification, web scraping, or market research. Key factors include IP quality (ISP vs residential vs datacenter), geographic coverage, uptime, and support.

**[ProxyTurk](https://proxyturk.com)** offers **50,000+ Turkish ISP proxies** across Turk Telekom, Vodafone, Turkcell, and Turknet, with 130+ subnets. Ideal for:

- Turkish e-commerce monitoring (Trendyol, Hepsiburada)
- Google Ads verification for Turkey campaigns
- Turkish SEO and SERP tracking
- Market research in the Turkish market

---

## Frequently Asked Questions

### 1. What is the difference between a proxy and a VPN?

A **proxy** typically forwards specific application traffic (e.g., HTTP/HTTPS) and can be configured per-app. A **VPN** encrypts and routes all system traffic through a remote server. Proxies are often used for scraping and geo-targeting; VPNs for general privacy and remote access.

### 2. What does "elite" or "high-anonymity" proxy mean?

An **elite proxy** does not add headers like `X-Forwarded-For` or `Via` that reveal the request came through a proxy. The destination server cannot easily tell that a proxy was used.

### 3. Why would I use ISP proxies instead of residential?

**ISP proxies** offer a balance of speed (datacenter infrastructure), trust (real ISP IPs), and cost. They are often sufficient for ad verification, SEO monitoring, and e-commerce scraping—and are typically cheaper and faster than residential proxies.

### 4. What is IP rotation, and when do I need it?

**IP rotation** means changing the outgoing IP for each request or session. You need it when making many requests to avoid rate limits and blocks. High-frequency scraping, ad verification across regions, and competitor monitoring typically require rotation.

### 5. Can I use proxies for Google Ads verification?

Yes. **ISP** or **residential proxies** from your target regions let you view Google Search and ads as users in those regions would see them. [ProxyTurk](https://proxyturk.com) provides Turkish ISP proxies for verifying Google Ads campaigns targeting Turkey.

---

## References & Further Reading

- [ProxyTurk — Turkish ISP Proxies](https://proxyturk.com)
- [Proxy Types: A Complete Guide](proxy-types.md)
- [What is a Proxy?](what-is-proxy.md)
- [Proxy for E-commerce](proxy-for-ecommerce.md)
- [Proxy for Google Ads](proxy-for-google-ads.md)
