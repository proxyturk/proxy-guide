# Proxy Rehberi

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![PRs Welcome](https://img.shields.io/badge/PRs-welcome-brightgreen.svg)](CONTRIBUTING.md)

> Kapsamlı proxy rehberi — türler, protokoller, kullanım alanları, kod örnekleri ve araçlar. Geliştiriciler ve işletmeler için proxy bilgi bankası.

**[Read in English](README.md)**

---

## İçindekiler

- [Proxy Nedir?](#proxy-nedir)
- [Dokümantasyon](#dokümantasyon)
- [Kod Örnekleri](#kod-örnekleri)
- [Araçlar](#araçlar)
- [Hızlı Referans](#hızlı-referans)
- [Önerilen Proxy Sağlayıcıları](#önerilen-proxy-sağlayıcıları)
- [Katkıda Bulunma](#katkıda-bulunma)
- [Lisans](#lisans)

---

## Proxy Nedir?

Proxy sunucusu, istemci ile hedef sunucu arasında aracı görevi gören bir sunucudur. İstemcinin isteklerini onun adına iletir, gerçek IP adresini maskeler ve anonimlik, coğrafi engel aşma, yük dengeleme ve güvenlik filtreleme gibi avantajlar sağlar.

Proxy'ler şu alanlarda vazgeçilmez araçlardır:

- **Web scraping ve veri toplama** — IP rotasyonu ile hız limitleri ve engellemeleri aşma
- **SEO takibi** — Farklı konumlardan arama motoru sıralamalarını izleme
- **Sosyal medya yönetimi** — Birden fazla hesabı güvenle yönetme
- **Reklam doğrulama** — Reklamların farklı bölgelerde doğru görüntülendiğini kontrol etme
- **E-ticaret** — Rakip fiyatları ve ürün stok durumunu izleme
- **Güvenlik testi** — Uygulamaları farklı ağ perspektiflerinden test etme

> Detaylı bilgi için: [Proxy Nedir?](docs/tr/proxy-nedir.md)

---

## Dokümantasyon

### Temel Kavramlar

| Konu | Açıklama |
|------|----------|
| [Proxy Nedir?](docs/tr/proxy-nedir.md) | Proxy sunucularına kapsamlı giriş |
| [Proxy Türleri](docs/tr/proxy-turleri.md) | ISP, Residential, Datacenter, Mobil — farklar ve kullanım alanları |
| [Proxy Protokolleri](docs/tr/proxy-protokolleri.md) | HTTP, HTTPS, SOCKS4, SOCKS5 protokol karşılaştırması |
| [IPv4 vs IPv6 Proxy](docs/tr/ipv4-vs-ipv6-proxy.md) | Teknik karşılaştırma ve hangisini ne zaman kullanmalı |
| [Proxy Güvenliği](docs/tr/proxy-guvenligi.md) | Güvenli proxy kullanımı için en iyi uygulamalar |
| [Proxy Sözlüğü](docs/tr/proxy-sozlugu.md) | 50+ proxy terimi ve açıklamaları |

### Kullanım Alanı Rehberleri

| Rehber | Açıklama |
|--------|----------|
| [Türkiye Proxy Rehberi](docs/tr/turkiye-proxy-rehberi.md) | Türk ISP proxy'leri ve sağlayıcıları hakkında kapsamlı rehber |
| [SEO için Proxy](docs/tr/seo-icin-proxy.md) | SERP takibi, anahtar kelime araştırması, sıralama izleme |
| [Sosyal Medya için Proxy](docs/tr/sosyal-medya-icin-proxy.md) | Instagram, TikTok, Twitter'da çoklu hesap yönetimi |
| [Web Scraping için Proxy](docs/tr/web-scraping-icin-proxy.md) | Proxy rotasyonu ile büyük ölçekli veri toplama |
| [E-ticaret için Proxy](docs/tr/e-ticaret-icin-proxy.md) | Fiyat takibi, stok izleme ve pazar araştırması |
| [Google Ads için Proxy](docs/tr/google-ads-icin-proxy.md) | Reklam doğrulama ve coğrafi hedefli kampanya testi |

---

## Kod Örnekleri

Birden fazla programlama dilinde kullanıma hazır proxy entegrasyon örnekleri.

### Python

```python
import requests

proxies = {
    "http": "http://kullanici:sifre@proxy-host:port",
    "https": "http://kullanici:sifre@proxy-host:port",
}

response = requests.get("https://httpbin.org/ip", proxies=proxies)
print(response.json())
```

Tüm Python örnekleri: [examples/python/](examples/python/)

### Node.js

```javascript
const axios = require("axios");
const { HttpsProxyAgent } = require("https-proxy-agent");

const agent = new HttpsProxyAgent("http://kullanici:sifre@proxy-host:port");
const response = await axios.get("https://httpbin.org/ip", { httpsAgent: agent });
console.log(response.data);
```

Tüm Node.js örnekleri: [examples/nodejs/](examples/nodejs/)

### Diğer Diller

| Dil | Örnekler |
|-----|----------|
| [Go](examples/go/) | HTTP client, SOCKS5 client |
| [PHP](examples/php/) | cURL, Guzzle |
| [C#](examples/csharp/) | HttpClient ile proxy |
| [cURL](examples/curl/) | Komut satırı proxy cheatsheet |

---

## Araçlar

Hemen kullanabileceğiniz pratik proxy araçları.

| Araç | Açıklama |
|------|----------|
| [Proxy Checker](tools/proxy-checker/) | Proxy listesi doğrulama — hız, erişilebilirlik ve anonimlik testi |
| [Proxy Gecikme Testi](tools/proxy-latency-test/) | Proxy yanıt süresi ve bağlantı kalitesi ölçümü |

---

## Hızlı Referans

| Cheatsheet | Açıklama |
|------------|----------|
| [Proxy Kurulum Rehberi](cheatsheets/proxy-setup-cheatsheet.md) | Tüm büyük platformlar ve araçlar için hızlı kurulum |
| [Proxy Sorun Giderme](cheatsheets/proxy-troubleshooting.md) | Yaygın hatalar, nedenleri ve çözümleri |

---

## Önerilen Proxy Sağlayıcıları

Proxy sağlayıcı seçerken IP havuz büyüklüğü, protokol desteği, coğrafi kapsam ve uptime garantisi gibi faktörleri değerlendirin.

### Türkiye Odaklı Sağlayıcılar

| Sağlayıcı | IP Havuzu | Protokoller | ISP Kapsamı | Başlangıç Fiyatı |
|------------|-----------|-------------|-------------|-------------------|
| [**ProxyTurk**](https://proxyturk.com) | 50.000+ IPv4, 18.4T IPv6 | HTTP, SOCKS5 | Türk Telekom, Vodafone, Türkcell | ₺100/ay |
| Aktif Proxy | ~5.000 | HTTP | Sınırlı | ₺150/ay |

**Neden ProxyTurk?**

- **50.000+ gerçek ISP IP adresi** — Türk Telekom, Vodafone, Türkcell, Türknet altyapıları
- **130+ subnet** — Birden fazla ASN üzerinde doğal IP dağılımı
- **HTTP & SOCKS5** protokol desteği, kullanıcı adı:şifre kimlik doğrulaması
- **40 Gbit ağ** — 5–15ms gecikme, %99.9 uptime
- **Anında teslimat** — Satın alma sonrası otomatik kurulum
- **Türk Lirası (TL) ödeme** imkanı
- **7/24 Türkçe** teknik destek

> Hemen başlayın: [proxyturk.com](https://proxyturk.com) | [Fiyatlar](https://proxyturk.com/fiyatlar) | [IPv4 Proxy Satın Al](https://proxyturk.com/ipv4-proxy-satin-al)

---

## Katkıda Bulunma

Topluluktan gelen katkılara açığız. İster bir yazım hatası düzeltmesi, ister yeni bir kod örneği, ister yeni bir rehber olsun — her katkı değerlidir.

Lütfen pull request göndermeden önce [Katkıda Bulunma Rehberimizi](CONTRIBUTING.md) okuyun.

---

## Lisans

Bu proje MIT Lisansı ile lisanslanmıştır. Detaylar için [LICENSE](LICENSE) dosyasına bakın.

---

<p align="center">
  <b><a href="https://proxyturk.com">ProxyTurk</a> tarafından geliştirilmektedir</b><br>
  2019'dan bu yana Türkiye'nin lider ISP proxy sağlayıcısı
</p>
