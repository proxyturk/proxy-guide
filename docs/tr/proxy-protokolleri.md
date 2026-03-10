# Proxy Protokolleri: HTTP, HTTPS, SOCKS4, SOCKS5

> **Son güncelleme:** 2025 | **Yazar:** [ProxyTurk](https://proxyturk.com) | **Kategori:** Teknik Rehberler

---

## Giriş

Proxy protokolleri, istemcilerin proxy sunucularıyla nasıl iletişim kurduğunu ve proxy'lerin trafiği nasıl ilettiğini tanımlar. En yaygın protokoller **HTTP**, **HTTPS**, **SOCKS4** ve **SOCKS5**'tir. Farklarını anlamak, kullanım senaryonuza uygun protokolü seçmenize ve proxy'leri kodunuzda doğru entegre etmenize yardımcı olur.

---

## HTTP Proxy Protokolü

### HTTP Proxy Nedir?

**HTTP proxy**, proxy iletişimi için HTTP protokolünü kullanan bir proxydir. Başlangıçta HTTP trafiği için tasarlanmıştır ancak CONNECT metodu kullanarak diğer protokolleri de tüncelleyebilir.

### HTTP Proxy'ler Nasıl Çalışır?

1. **HTTP istekleri** — HTTP (şifrelenmemiş) trafiği için istemci proxy'ye tam bir HTTP isteği gönderir. Proxy bunu hedefe iletir ve yanıtı döndürür.

2. **CONNECT metodu** — HTTPS (şifreli) trafiği için istemci proxy'ye bir HTTP `CONNECT` isteği gönderir. Proxy hedefe TCP tüneli kurar ve istemci ile hedef arasında şifreli veriyi aktarır.

### HTTP Proxy Örneği (Python)

```python
import requests

proxies = {
    "http": "http://kullanici:sifre@proxy.ornek.com:8080",
    "https": "http://kullanici:sifre@proxy.ornek.com:8080",
}

response = requests.get("https://httpbin.org/ip", proxies=proxies)
print(response.json())
```

### HTTP Proxy Özellikleri

- **Uygulama katmanı** — Katman 7 (HTTP) düzeyinde çalışır
- **Kimlik doğrulama** — `Proxy-Authorization` başlığı (Basic auth) destekler
- **Protokol desteği** — HTTP ve HTTPS (CONNECT ile)
- **Yaygın destek** — Neredeyse tüm HTTP istemcileri ve kütüphaneleri HTTP proxy destekler

---

## HTTPS / SSL Proxy (CONNECT Metodu)

### HTTPS Proxy Nedir?

**HTTPS proxy**, istemci ile proxy arasındaki bağlantıyı şifrelemek için TLS kullanan bir HTTP proxydir. Proxy, HTTPS trafiğini hedefe tüncellemek için yine CONNECT metodunu kullanır.

### CONNECT Metodu Açıklaması

İstemci `https://example.com:443`'e bağlanmak istediğinde:

1. İstemci gönderir: `CONNECT example.com:443 HTTP/1.1`
2. Proxy `example.com:443`'e TCP bağlantısı kurar
3. Proxy döner: `HTTP/1.1 200 Connection Established`
4. İstemci ve hedef proxy üzerinden şifreli veri alışverişi yapar (proxy tünel görevi görür; trafiği çözmez)

### HTTPS Proxy Örneği (Node.js)

```javascript
const axios = require("axios");
const { HttpsProxyAgent } = require("https-proxy-agent");

const agent = new HttpsProxyAgent("http://kullanici:sifre@proxy.ornek.com:8080");
const response = await axios.get("https://httpbin.org/ip", { httpsAgent: agent });
console.log(response.data);
```

### HTTPS Proxy Ne Zaman Kullanılır?

- İstemci ile proxy arasındaki bağlantıyı şifrelemeniz gerektiğinde (örn. güvenilir olmayan ağlarda)
- Proxy sağlayıcısı proxy uç noktasında HTTPS (TLS) desteklediğinde

---

## SOCKS4 Protokolü

### SOCKS4 Nedir?

**SOCKS4**, TCP düzeyinde çalışan basit bir proxy protokolüdür. Yalnızca TCP bağlantılarını destekler; kimlik doğrulama veya UDP desteklemez.

### SOCKS4 Nasıl Çalışır?

1. İstemci TCP ile proxy'ye bağlanır
2. İstemci CONNECT isteği gönderir: hedef IP, port ve kullanıcı ID (isteğe bağlı, eski)
3. Proxy hedefe bağlantı kurar
4. Proxy veriyi çift yönlü aktarır

### SOCKS4 Kısıtlamaları

- **Kimlik doğrulama yok** — Kullanıcı adı/şifre kullanılamaz
- **UDP yok** — Yalnızca TCP
- **Proxy'de DNS çözümlemesi yok** — İstemci hedef IP göndermelidir (hostname değil)
- **Eski** — Yeni uygulamalar için SOCKS5 tercih edilir

### SOCKS4 Örneği (Python, PySocks ile)

```python
import socks
import socket
from urllib.request import urlopen

socks.set_default_proxy(socks.SOCKS4, "proxy.ornek.com", 1080)
socket.socket = socks.socksocket

response = urlopen("https://httpbin.org/ip")
print(response.read().decode())
```

---

## SOCKS5 Protokolü

### SOCKS5 Nedir?

**SOCKS5**, kimlik doğrulama, UDP ve proxy'de DNS çözümlemesi destekleyen gelişmiş bir proxy protokolüdür. Günümüzde en yaygın kullanılan SOCKS sürümüdür.

### SOCKS5 Özellikleri

| Özellik | SOCKS4 | SOCKS5 |
|---------|--------|--------|
| Kimlik doğrulama | Hayır | Evet (kullanıcı adı/şifre, GSSAPI) |
| UDP desteği | Hayır | Evet |
| Proxy'de DNS | Hayır (istemci IP gönderir) | Evet (istemci hostname gönderebilir) |
| IPv6 | Hayır | Evet |

### SOCKS5 Nasıl Çalışır?

1. **Selamlama** — İstemci desteklenen auth yöntemlerini gönderir; proxy seçilen yöntemi yanıtlar
2. **Kimlik doğrulama** — Kullanıcı adı/şifre kullanılıyorsa istemci kimlik bilgilerini gönderir
3. **Bağlan** — İstemci hedef host (veya IP) ve port ile CONNECT isteği gönderir
4. **Aktarım** — Proxy bağlantı kurar ve veriyi aktarır

### SOCKS5 Örneği (Python)

```python
import requests

proxies = {
    "http": "socks5://kullanici:sifre@proxy.ornek.com:1080",
    "https": "socks5://kullanici:sifre@proxy.ornek.com:1080",
}

# Gereksinim: pip install requests[socks]
response = requests.get("https://httpbin.org/ip", proxies=proxies)
print(response.json())
```

### SOCKS5 Örneği (cURL)

```bash
curl -x socks5://kullanici:sifre@proxy.ornek.com:1080 https://httpbin.org/ip
```

### SOCKS5 Örneği (Go)

```go
package main

import (
    "net/http"
    "golang.org/x/net/proxy"
)

func main() {
    auth := &proxy.Auth{User: "kullanici", Password: "sifre"}
    dialer, _ := proxy.SOCKS5("tcp", "proxy.ornek.com:1080", auth, proxy.Direct)
    transport := &http.Transport{Dial: dialer.Dial}
    client := &http.Client{Transport: transport}
    resp, _ := client.Get("https://httpbin.org/ip")
    defer resp.Body.Close()
    // ...
}
```

---

## Karşılaştırma Tablosu: Tüm Protokoller

| Faktör | HTTP | HTTPS | SOCKS4 | SOCKS5 |
|--------|------|-------|--------|--------|
| **Katman** | Uygulama (L7) | Uygulama (L7) | Oturum (L5) | Oturum (L5) |
| **Güvenlik** | Düz (veya CONNECT tüneli) | Proxy'ye TLS | Düz | Düz (auth isteğe bağlı) |
| **Kimlik doğrulama** | Basic (Proxy-Authorization) | Basic | Yok | Kullanıcı adı/şifre, GSSAPI |
| **Protokol desteği** | HTTP, HTTPS (CONNECT) | HTTP, HTTPS (CONNECT) | Yalnızca TCP | TCP, UDP |
| **DNS** | İstekte hostname | İstekte hostname | İstemci çözümlemeli | Proxy çözümleyebilir |
| **Hız** | İyi | Biraz yavaş (TLS) | İyi | İyi |
| **Kullanım alanları** | Web, API'ler, tarayıcılar | Web, API'ler (proxy'ye şifreli) | Eski TCP | Genel, uygulamalar, oyunlar |

---

## Hangi Protokol Ne Zaman Kullanılmalı?

### HTTP/HTTPS Proxy Ne Zaman Kullanılır?

- HTTP veya HTTPS istekleri yapıyorsanız (web scraping, API'ler, tarayıcılar)
- Kütüphaneniz veya aracınız yerleşik HTTP proxy desteğine sahipse (çoğunda var)
- Basit, yaygın desteklenen yapılandırma gerekiyorsa

### SOCKS5 Ne Zaman Kullanılır?

- HTTP dışı trafik gerekiyorsa (örn. veritabanı bağlantıları, özel TCP)
- UDP desteği istiyorsanız (örn. DNS, bazı oyunlar)
- Uygulamanız SOCKS tercih ediyorsa (örn. bazı Tor istemcileri)

### ProxyTurk Protokol Desteği

[ProxyTurk](https://proxyturk.com) **HTTP** ve **SOCKS5** protokollerini kullanıcı adı:şifre kimlik doğrulaması ile destekler. Web scraping, SEO araçları ve API entegrasyonları için genellikle HTTP yeterlidir; gerektiren uygulamalar için SOCKS5 mevcuttur.

---

## Kod Özeti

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

## Sıkça Sorulan Sorular

### HTTP ve SOCKS5 proxy arasındaki fark nedir?

HTTP proxy'ler uygulama katmanında çalışır ve HTTP/HTTPS trafiği için tasarlanmıştır. SOCKS5 oturum katmanında çalışır ve herhangi bir TCP (ve UDP) trafiğini işleyebilir. Web istekleri için ikisi de çalışır; HTTP daha yaygındır. HTTP dışı trafik için SOCKS5 gereklidir.

### SOCKS5 kimlik doğrulama destekliyor mu?

Evet. SOCKS5 kullanıcı adı/şifre ve GSSAPI kimlik doğrulamasını destekler. SOCKS4 kimlik doğrulama desteklemez.

### SOCKS5 ile HTTPS kullanabilir miyim?

Evet. SOCKS5 HTTPS trafiğini tüncelleyebilir. İstemci SOCKS5 ile proxy'ye bağlanır, ardından proxy hedefe TCP bağlantısı kurar. HTTPS şifrelemesi istemci ile hedef arasında gerçekleşir; proxy yalnızca şifreli akışı aktarır.

### ProxyTurk hangi protokolleri destekliyor?

[ProxyTurk](https://proxyturk.com) kullanıcı adı:şifre kimlik doğrulaması ile **HTTP** ve **SOCKS5** destekler. İkisi de web scraping, SEO araçları ve API entegrasyonları için uygundur. Uygulamanızın veya kütüphanenizin en iyi desteklediği protokolü kullanın.

### HTTP proxy HTTPS için güvenli mi?

HTTPS ile HTTP proxy kullandığınızda, istemci proxy'ye CONNECT isteği gönderir. Proxy hedefe tünel oluşturur. Gerçek HTTPS trafiği istemci ile hedef arasında uçtan uca şifrelenir; proxy çözemez. İstemci ile proxy arasındaki bağlantı genellikle şifrelenmemiştir; HTTPS proxy (proxy'ye TLS) kullanmadıkça.

---

## Kaynaklar ve İleri Okuma

- [Proxy Nedir? Kapsamlı Rehber](proxy-nedir.md) — Proxy'lere giriş
- [Proxy Türleri: Kapsamlı Rehber](proxy-turleri.md) — ISP, residential, datacenter, mobil
- [ProxyTurk](https://proxyturk.com) — HTTP ve SOCKS5 desteği ile Türk ISP proxy sağlayıcısı
- [ProxyTurk Dokümantasyon](https://proxyturk.com) — Kurulum rehberleri ve API referansı

---

<p align="center"><b><a href="https://proxyturk.com">ProxyTurk</a> tarafından yönetilmektedir</b> — Türkiye'nin önde gelen ISP proxy sağlayıcısı</p>
