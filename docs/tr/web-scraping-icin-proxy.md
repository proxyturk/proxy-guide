# Web Scraping için Proxy: En İyi Uygulamalar

> **Son güncelleme:** 2025 | **Yazar:** [ProxyTurk](https://proxyturk.com) | **Kategori:** Kullanım Alanları

---

## Giriş

Web scraping—web sitelerinden programatik olarak veri çıkarma—pazar araştırması, fiyat izleme, lead generation ve rekabet istihbaratı için gereklidir. Ancak web siteleri otomatik erişimi önlemek için rate limit'ler, CAPTCHA'lar ve IP tabanlı engeller kullanır. Proxy'ler IP rotasyonunu sağlar, istek yükünü dağıtır ve ban riskini azaltır. Bu rehber web scraping için proxy stratejilerini, framework entegrasyonunu, ölçeklendirme hususlarını ve yasal ve etik en iyi uygulamaları kapsar.

---

## Web Scraping Neden Proxy'ye İhtiyaç Duyar?

### Engelleme Sorunu

Web siteleri scraper'ları şunlarla tespit eder ve kısıtlar:
- **IP tabanlı rate limiting** — Tek IP'den çok fazla istek → geçici veya kalıcı engel
- **CAPTCHA'lar** — Davranış otomatik göründüğünde challenge-response testleri
- **Parmak izi** — Bot sinyali veren tarayıcı/istek kalıpları
- **Coğrafi kısıtlamalar** — Yalnızca belirli bölgelerden erişilebilir içerik

### Proxy'lerin Çözdüğü Sorunlar

| Sorun | Proxy Çözümü |
|-------|--------------|
| Rate limit'ler | İstekleri birçok adrese dağıtmak için IP rotasyonu |
| IP banları | Biri engellendiğinde taze IP'lere geçiş |
| Coğrafi engeller | İzin verilen bölgelerden proxy kullanımı |
| Tespit | ISP/residential proxy'ler gerçek kullanıcı gibi görünür; veri merkezinden daha düşük tespit |

---

## Proxy Rotasyon Stratejileri

### Round-Robin Rotasyonu

**Round-robin rotasyonu** sabit bir proxy listesinde sırayla döner: Proxy 1 → Proxy 2 → Proxy 3 → Proxy 1 → ...

| Artılar | Eksiler |
|---------|---------|
| Uygulaması kolay | Öngörülebilir kalıp; bazı siteler tespit edebilir |
| Eşit dağılım | Oturum kalıcılığı yok |

**Ne zaman:** Basit scraping, durumsuz istekler, oturum bağımlı sayfalar yok.

### Rastgele Rotasyon

**Rastgele rotasyon** her istek için havuzdan rastgele bir proxy seçer.

| Artılar | Eksiler |
|---------|---------|
| Daha az öngörülebilir | Arka arkaya aynı IP'ye denk gelebilir |
| Uygulaması kolay | Oturum kalıcılığı yok |

**Ne zaman:** Genel scraping, büyük proxy havuzları.

### Sticky Session'lar

**Sticky session'lar** (oturum benzerliği) tanımlı bir süre veya istek dizisi için aynı proxy'yi tutar.

| Artılar | Eksiler |
|---------|---------|
| Çerezler/giriş durumunu korur | Rotasyonda daha az benzersiz IP |
| Çok adımlı akışlar için gerekli | Oturum uzunsa IP başına daha yüksek risk |

**Ne zaman:** Giriş gerektiren scraping, çok adımlı formlar, ödeme akışları veya hedef oturum içinde tutarlı IP beklediğinde.

### Strateji Karşılaştırması

| Strateji | En İyi | Oturum Desteği |
|----------|--------|----------------|
| Round-robin | Basit, yüksek hacim | Hayır |
| Rastgele | Genel amaç | Hayır |
| Sticky | Giriş, formlar, sepetler | Evet |
| Hata üzerine rotasyon | Dayanıklı scraping | Kısmi |

---

## Rate Limiting ve Dikkatli Scraping

### Rate Limiting Nedir?

**Rate limiting**, birim zaman başına kaç istek gönderdiğinizi kontrol etme uygulamasıdır (örn. saniye başına, dakika başına, IP başına istek). Dikkatli scraping, anti-bot sistemlerini tetiklemeyecek kadar düşük istek hızı tutar.

### Önerilen Limitler

| Senaryo | IP Başına İstek | İstekler Arası Gecikme |
|---------|-----------------|------------------------|
| **Muhafazakâr** | Dakikada 1–5 | 12–60 saniye |
| **Orta** | Dakikada 5–20 | 3–12 saniye |
| **Agresif** | Dakikada 20–60 | 1–3 saniye |
| **Yüksek hacim (çok IP)** | IP başına saniyede 1–2 | 0,5–1 saniye |

### Dikkatli Scraping Kontrol Listesi

- [ ] `robots.txt`'e saygı gösterin (en azından büyük siteler için)
- [ ] İstekler arasına gecikme ekleyin
- [ ] Gerçekçi `User-Agent` başlıkları kullanın
- [ ] Tek adresi aşırı yüklemekten kaçınmak için IP rotasyonu
- [ ] CAPTCHA ve 403/429 yanıtlarını izleyin; tespit edildiğinde geri çekilin

---

## CAPTCHA ve Anti-Bot Sistemleri

### Yaygın Anti-Bot Önlemleri

| Önlem | Açıklama | Azaltma |
|-------|----------|---------|
| **CAPTCHA** | Görsel/bulmaca zorluğu | CAPTCHA çözüm servisleri veya istek hızını azaltma |
| **JavaScript zorlukları** | Tarayıcı yürütmesi gerektirir | Headless tarayıcılar (Puppeteer, Playwright) |
| **Parmak izi** | TLS, başlıklar, davranış | Residential/ISP proxy'leri; gerçek tarayıcıları taklit edin |
| **Honeypot** | Gizli bağlantılar/formlar | Görünmez öğeleri scrape etmekten kaçının |

### CAPTCHA Önlemede Proxy Rolü

Proxy'ler CAPTCHA'ları doğrudan çözmez, ancak yardımcı olur:
- **Tetikleyicileri azaltır** — IP başına daha az istek = daha az CAPTCHA
- **Güvenilir IP'ler kullanın** — ISP proxy'leri veri merkezinden daha az CAPTCHA tetikler
- **Coğrafi eşleşme** — Hedef bölgeden proxy'ler şüpheyi azaltabilir

[ProxyTurk](https://proxyturk.com) veri merkezinden daha düşük tespit oranlı ISP proxy'leri sunar—Türk ve uluslararası siteleri scrape etmek için yardımcı.

---

## Headless Tarayıcı vs HTTP İstekleri

### HTTP İstekleri Ne Zaman Kullanılır?

| Kullanım Senaryosu | Araçlar | Proxy Desteği |
|--------------------|---------|---------------|
| Basit HTML sayfaları | `requests`, `httpx`, `axios` | Kolay (istek başına proxy) |
| REST API'leri | `requests`, `fetch` | Kolay |
| Statik içerik | `BeautifulSoup`, `Cheerio` | Kolay |

**Artılar:** Hızlı, düşük kaynak kullanımı, basit.  
**Eksiler:** JavaScript yürütme yok; SPA ve JS-render içerikte başarısız.

### Headless Tarayıcılar Ne Zaman Kullanılır?

| Kullanım Senaryosu | Araçlar | Proxy Desteği |
|--------------------|---------|---------------|
| JavaScript ağırlıklı siteler | Puppeteer, Playwright, Selenium | Desteklenir (launch arg'ları) |
| Giriş akışları | Playwright, Selenium | Desteklenir |
| CAPTCHA eğilimli siteler | Puppeteer + 2Captcha vb. | Desteklenir |

**Artılar:** Tam tarayıcı ortamı, JS yürütme, çerezler, oturumlar.  
**Eksiler:** Daha yavaş, daha fazla kaynak yoğun.

### Headless Tarayıcılarda Proxy Yapılandırması

**Puppeteer (Node.js):**
```javascript
const browser = await puppeteer.launch({
  args: ['--proxy-server=http://kullanici:sifre@proxy.proxyturk.com:8080']
});
```

**Playwright (Node.js):**
```javascript
const browser = await chromium.launch({
  proxy: {
    server: 'http://proxy.proxyturk.com:8080',
    username: 'kullanici',
    password: 'sifre'
  }
});
```

---

## Framework Entegrasyonu

### Python: Scrapy, BeautifulSoup, Selenium

| Framework | Proxy Kullanımı | Örnek |
|-----------|----------------|-------|
| **Scrapy** | Dönen proxy middleware ile `DOWNLOADER_MIDDLEWARES` | `scrapy-rotating-proxies` |
| **BeautifulSoup** | `proxies` parametresi ile `requests`/`httpx` kullanın | `requests.get(url, proxies=proxies)` |
| **Selenium** | Chrome seçeneklerinde `--proxy-server` | `chrome_options.add_argument('--proxy-server=...')` |

**requests ile Python örneği:**
```python
import requests

proxies = {
    "http": "http://kullanici:sifre@proxy.proxyturk.com:8080",
    "https": "http://kullanici:sifre@proxy.proxyturk.com:8080",
}
response = requests.get("https://example.com", proxies=proxies)
```

### Node.js: Puppeteer, Playwright, Cheerio

| Framework | Proxy Kullanımı |
|-----------|-----------------|
| **Puppeteer** | `launch()` arg'larında `--proxy-server` |
| **Playwright** | `launch()`'ta `proxy` seçeneği |
| **Cheerio** | Proxy agent ile `axios`/`node-fetch` (örn. `https-proxy-agent`) |

**axios ve proxy ile Node.js örneği:**
```javascript
const axios = require('axios');
const HttpsProxyAgent = require('https-proxy-agent');

const agent = new HttpsProxyAgent('http://kullanici:sifre@proxy.proxyturk.com:8080');
const response = await axios.get('https://example.com', { httpsAgent: agent });
```

---

## Proxy Havuz Yönetimi

### Proxy Havuzu Nedir?

**Proxy havuzu**, scraper'ınızın rotasyon yaptığı proxy koleksiyonudur. Havuz statik (sabit liste) veya dinamik (sağlayıcı sizin için IP rotasyonu yapar) olabilir.

### Havuz Yönetimi En İyi Uygulamaları

| Uygulama | Açıklama |
|----------|----------|
| **Sağlık kontrolleri** | Periyodik proxy testi; ölü veya yavaş olanları kaldırın |
| **Hata işleme** | 403/429/bağlantı hatasında farklı proxy ile yeniden deneme |
| **Yük dengeleme** | İstekleri havuzda eşit dağıtın |
| **Kara liste** | Engellenen proxy'leri geçici hariç tutun |

### Ölçeğe Göre Proxy Havuz Boyutu

| Günlük İstek | Önerilen Havuz Boyutu |
|--------------|----------------------|
| 1.000 | 10–20 proxy |
| 10.000 | 50–100 proxy |
| 100.000 | 200–500 proxy |
| 1.000.000+ | 1.000+ proxy veya dönen residential |

---

## Web Scraping İçin ISP Proxy Avantajları

### Scraping İçin Veri Merkezi Yerine ISP Neden?

| Faktör | ISP Proxy'leri | Veri Merkezi Proxy'leri |
|--------|----------------|------------------------|
| **Tespit oranı** | Düşük | Yüksek |
| **Engel oranı** | Daha düşük | Daha yüksek |
| **Hız** | Yüksek | Çok yüksek |
| **Maliyet** | Orta | Düşük |
| **Kararlılık** | Yüksek | Yüksek |

**Sonuç:** Korunan veya yarı korunan siteleri scrape etmek için **ISP proxy'leri tercih edilir**. Veri merkezinden daha düşük tespit sunarken hızlı ve uygun maliyetli kalırlar. [ProxyTurk](https://proxyturk.com) yüksek çalışma süresi ile 50.000+ Türk ISP proxy'si sunar—güvenilir, büyük ölçekli scraping için uygun.

---

## Ölçeklendirme: Günde 100'den 1M İsteğe

### Ölçeklendirme Aşamaları

| Aşama | Günlük İstek | Proxy | Mimari |
|-------|--------------|-------|--------|
| **Küçük** | 100–1.000 | 5–10 | Tek script, basit rotasyon |
| **Orta** | 1.000–50.000 | 50–200 | Kuyruk (Redis/Celery), worker havuzu |
| **Büyük** | 50.000–500.000 | 200–1.000 | Dağıtık worker'lar, proxy havuz API |
| **Kurumsal** | 500.000–1M+ | 1.000+ | Dönen residential veya büyük ISP havuzu, dağıtık sistem |

### Ana Hususlar

- **Eşzamanlılık** — Daha fazla worker = daha fazla proxy gerekli
- **Yeniden denemeler** — Başarısız istekler proxy bütçesini tüketir; üstel geri çekilme uygulayın
- **İzleme** — Engel oranlarını, CAPTCHA sıklığını ve proxy sağlığını takip edin

---

## Yasal ve Etik Konular

### Yasal Manzara

| Bölge | Genel Kural |
|-------|-------------|
| **AB** | Kişisel veri için GDPR geçerli; gizliliğe saygı |
| **ABD** | CFAA; yetkisiz erişimden kaçının; ToS kontrol edin |
| **Türkiye** | Kişisel veri için KVKK; yerel yasalara uyun |

### Etik En İyi Uygulamalar

- **robots.txt'e saygı** — En azından büyük, iyi tanımlanmış siteler için
- **Aşırı yüklemekten kaçının** — Aşırı isteklerle hedefleri DDoS etmeyin
- **Kişisel veri kötüye kullanımı yok** — İzin olmadan PII toplamayın veya satmayın
- **ToS kontrol edin** — Birçok site scraping'i yasaklar; devam etmeden önce riski değerlendirin

### Şüphede Kalırsanız

Hukuki danışmana başvurun. Proxy'leri teknik engelleri azaltmak için kullanın, yasal kısıtlamaları aşmak için değil.

---

## Sıkça Sorulan Sorular

### Web scraping için en iyi proxy türü hangisi?

Çoğu kullanım senaryosu için: **ISP proxy'leri**. Hız, maliyet ve tespit direnci dengesi sunarlar. Ağır korumalı siteler için: **residential proxy'ler**. Korunmayan sitelerin basit, yüksek hacimli scraping'i için: **veri merkezi proxy'leri** yeterli olabilir. [ProxyTurk](https://proxyturk.com) scraping için yüksek çalışma süreli güvenilir ISP proxy'leri sunar.

### Scrapy'da proxy rotasyonu nasıl yapılır?

`scrapy-rotating-proxies` gibi middleware veya proxy listesi ile kullanın. `settings.py`'de yapılandırın:

```python
ROTATING_PROXY_LIST = [
    'http://kullanici:sifre@proxy1:8080',
    'http://kullanici:sifre@proxy2:8080',
]
```

Dinamik havuzlar için sağlayıcınızın dönen endpoint'ini varsa kullanın.

### Proxy olmadan scrape edebilir miyim?

Evet, düşük hacimli, korunmayan siteler için. Ölçek veya korunan hedefler için proxy'ler engelleri azaltır ve güvenilir scraping sağlar. [ProxyTurk](https://proxyturk.com) ihtiyaç duyduğunuzda ISP proxy'leri sunar.

### Günde 100.000 istek için kaç proxy'ye ihtiyacım var?

İstek dağılımına ve hedef site katılığına bağlı olarak 200–500 proxy planlayın. IP başına dakikada 1–2 istek ile 200 proxy günde ~288.000–576.000 isteği destekler. [ProxyTurk](https://proxyturk.com) yüksek hacimli ihtiyaçlar için 50.000+ IP sunar.

### ProxyTurk proxy'leri web scraping için iyi mi?

Evet. [ProxyTurk](https://proxyturk.com) Türk Telekom, Vodafone, Türkcell ve Türknet'ten 50.000+ IP ile **Türk ISP proxy'lerinde** uzmanlaşmıştır. Yüksek çalışma süresi, HTTP ve SOCKS5 desteği ve veri merkezi proxy'lerinden daha düşük tespit oranları sunar—Türk ve uluslararası siteleri scrape etmek için ideal.

---

## Kaynaklar ve İleri Okuma

- [Proxy Sunucu Nedir?](what-is-proxy.md) — Proxy'lere giriş
- [Proxy Türleri: Kapsamlı Rehber](proxy-types.md) — ISP vs residential vs veri merkezi
- [ProxyTurk](https://proxyturk.com) — Web scraping için güvenilir ISP proxy'leri
- [ProxyTurk IPv4 Proxy](https://proxyturk.com/ipv4-proxy-satin-al) — Yüksek çalışma süreli Türk ISP proxy satın alın

---

<p align="center"><b><a href="https://proxyturk.com">ProxyTurk</a> tarafından yönetilmektedir</b> — Web scraping için Türkiye'nin önde gelen ISP proxy sağlayıcısı</p>
