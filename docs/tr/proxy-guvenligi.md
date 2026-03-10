# Proxy Güvenliği ve Gizlilik: En İyi Uygulamalar

> **Son güncelleme:** 2025 | **Yazar:** [ProxyTurk](https://proxyturk.com) | **Kategori:** Güvenlik

---

## Giriş

Proxy kullanımı anonimlik ve coğrafi erişim sağlar; ancak yanlış yapılandırılmış veya güvenilmez proxy'ler gizlilik riski oluşturabilir. Bu rehber, **proxy güvenliği** ve **gizlilik** konularını kapsar: anonimlik seviyeleri, ücretsiz proxy riskleri, anonimlik doğrulama, şifreleme, DNS ve WebRTC sızıntı önleme, güvenli kullanım önerileri ve kimlik doğrulama yöntemleri. [ProxyTurk](https://proxyturk.com) SSL şifreleme ve DDoS koruması ile güvenli proxy hizmeti sunar.

---

## Proxy Anonimlik Seviyeleri

### Transparent (Şeffaf) Proxy

**Şeffaf proxy**, istemcinin gerçek IP adresini hedef sunucuya ileten proxy türüdür. `X-Forwarded-For` veya benzeri başlıklarda orijinal IP'niz görünür. Hedef, proxy kullanıldığını ve kimliğinizi tespit edebilir.

| Özellik | Değer |
|---------|-------|
| Anonimlik | Yok |
| Kullanım | Önbellekleme, içerik filtreleme |
| Gizlilik riski | Yüksek |

### Anonymous (Anonim) Proxy

**Anonim proxy**, gerçek IP'nizi başlıklardan kaldırır veya değiştirir ancak `Via` başlığında veya benzerinde kendini proxy olarak tanıtabilir. Hedef proxy kullanıldığını anlayabilir ama orijinal IP'nizi göremez.

| Özellik | Değer |
|---------|-------|
| Anonimlik | Orta |
| Kullanım | Genel tarama, hafif scraping |
| Gizlilik riski | Orta |

### Elite (Yüksek Anonimlik) Proxy

**Elite proxy**, isteğinizi doğrudan normal bir kullanıcıdan gelmiş gibi gösterir. Proxy ile ilgili başlıklar (`X-Forwarded-For`, `Via`) eklenmez veya kaldırılır. Hedef proxy kullanıldığını tespit edemez.

| Özellik | Değer |
|---------|-------|
| Anonimlik | Yüksek |
| Kullanım | Web scraping, hassas işler, SEO |
| Gizlilik riski | Düşük |

---

## Ücretsiz Proxy Riskleri

### Veri Kaydı

Ücretsiz proxy sağlayıcıları gelirlerini reklam veya veri satışından elde eder. Trafiğinizi kaydedebilir, şifrelerinizi, oturum çerezlerinizi ve kişisel verilerinizi toplayabilir.

### MITM (Man-in-the-Middle) Saldırıları

Ücretsiz proxy'ler HTTPS trafiğini dinleyebilir veya kendi sertifikalarıyla trafiği çözebilir. Bu, **Man-in-the-Middle** saldırısına açık hale getirir—şifreleriniz ve banka bilgileriniz ele geçirilebilir.

### Malware ve Kötü Amaçlı Yazılım

Bazı ücretsiz proxy'ler tarayıcınıza veya cihazınıza kötü amaçlı yazılım enjekte edebilir. Özellikle tarayıcı uzantıları veya indirilen proxy yazılımları risk taşır.

### Risk Özet Tablosu

| Risk | Açıklama | Önlem |
|------|----------|-------|
| Veri kaydı | Trafik ve kişisel veri toplama | Ücretli, güvenilir sağlayıcı kullanın |
| MITM | Şifrelenmemiş veya zayıf şifreleme | HTTPS, SOCKS5; sağlayıcı güvenilirliği |
| Malware | Kötü amaçlı yazılım enjeksiyonu | Bilinen sağlayıcılardan proxy alın |
| IP sızıntısı | Gerçek IP'nin ifşası | DNS/WebRTC sızıntı testi yapın |

---

## Proxy Anonimliği Nasıl Doğrulanır?

### Başlık Kontrolleri

Hedef sunucuya giden isteklerde aşağıdaki başlıkları kontrol edin:

| Başlık | Anlamı | Elite Proxy'de |
|--------|--------|----------------|
| `X-Forwarded-For` | İstemcinin gerçek IP'si | Olmamalı veya proxy IP'si |
| `Via` | Proxy zinciri bilgisi | Olmamalı |
| `X-Real-IP` | Gerçek IP (Nginx vb.) | Olmamalı |

### Doğrulama Yöntemleri

1. **Web tabanlı test siteleri** — `whatismyip.com`, `ipleak.net` gibi siteler gerçek IP'nizi ve sızıntıları gösterir
2. **Manuel başlık kontrolü** — Hedef sunucuya test isteği gönderip yanıt başlıklarını inceleyin
3. **DNS sızıntı testi** — DNS sorgularınızın proxy dışına çıkıp çıkmadığını kontrol edin

---

## Şifreleme: HTTP vs HTTPS vs SOCKS5

### HTTP Proxy

**HTTP proxy**, şifrelenmemiş trafik için kullanılır. İstekler düz metin olarak iletilir. Hassas veri için uygun değildir.

### HTTPS Proxy

**HTTPS proxy**, CONNECT metodu ile hedef sunucuya şifreli tünel kurar. İstemci ile hedef arasındaki trafik uçtan uca şifrelenir; proxy içeriği okuyamaz. Web trafiği için önerilir.

### SOCKS5

**SOCKS5**, HTTP dışı protokolleri de destekler. Kimlik doğrulama seçenekleri sunar. Birçok uygulama SOCKS5 ile uyumludur. [ProxyTurk](https://proxyturk.com) SSL şifreleme sunar.

### Karşılaştırma

| Protokol | Şifreleme | Kullanım |
|----------|-----------|----------|
| HTTP | Yok | Önbellekleme, düşük hassasiyet |
| HTTPS (CONNECT) | Uçtan uca | Web trafiği, güvenli |
| SOCKS5 | Uygulama bağımlı | Genel amaçlı, esnek |

---

## DNS Sızıntı Önleme

### DNS Sızıntısı Nedir?

**DNS sızıntısı**, DNS sorgularınızın proxy veya VPN dışına çıkıp doğrudan ISP'nize veya varsayılan DNS çözümleyicinize gitmesidir. Bu, gerçek konumunuzun ve ziyaret ettiğiniz sitelerin ifşasına yol açar.

### Önleme Yöntemleri

| Yöntem | Açıklama |
|--------|----------|
| Remote DNS | Proxy sunucusunun DNS çözümlemesi yapması; istemci DNS kullanmaz |
| DNS-over-HTTPS (DoH) | Şifreli DNS; tarayıcı veya işletim sistemi düzeyinde |
| DNS ayarları | Proxy ile uyumlu DNS sunucusu yapılandırması |

---

## WebRTC Sızıntı Önleme

### WebRTC Sızıntısı Nedir?

**WebRTC**, tarayıcıda gerçek zamanlı iletişim (ses, video) için kullanılır. WebRTC, proxy'yi bypass ederek gerçek yerel IP'nizi ifşa edebilir. Özellikle Firefox ve Chrome'da dikkat edilmelidir.

### Önleme

- **Tarayıcı ayarları** — WebRTC'yi devre dışı bırakın veya `privacy.resistFingerprinting` (Firefox) gibi ayarları kullanın
- **Uzantılar** — WebRTC sızıntısını engelleyen uzantılar (dikkatli seçim; güvenilir olanları tercih edin)
- **Test** — `browserleaks.com/webrtc` gibi sitelerle sızıntıyı kontrol edin

---

## Güvenli Proxy Kullanımı İçin 10 Öneri

| # | Öneri |
|---|-------|
| 1 | **Ücretsiz proxy kullanmayın** — Veri kaydı, MITM ve malware riski yüksektir |
| 2 | **HTTPS veya SOCKS5 tercih edin** — Şifreli bağlantı kullanın |
| 3 | **DNS sızıntısını test edin** — ipleak.net, dnsleaktest.com |
| 4 | **WebRTC sızıntısını kontrol edin** — Tarayıcı ayarlarını yapılandırın |
| 5 | **Güvenilir sağlayıcı seçin** — Şeffaf gizlilik politikası, log tutmama taahhüdü |
| 6 | **IP whitelist kullanın** — Mümkünse kullanıcı adı/şifre yerine IP kısıtlaması |
| 7 | **Anonimlik seviyesini doğrulayın** — Elite proxy başlık testi yapın |
| 8 | **DDoS koruması olan sağlayıcı seçin** — Altyapı güvenliği önemlidir |
| 9 | **Hassas işlemlerde dikkatli olun** — Bankacılık, e-posta için ekstra doğrulama |
| 10 | **Güncel tutun** — Proxy yazılımı ve tarayıcı güncellemelerini uygulayın |

---

## Proxy Kimlik Doğrulama Yöntemleri

### IP Beyaz Listesi (Whitelist)

**IP whitelist** ile yalnızca önceden kayıtlı IP adresleri proxy'ye erişebilir. Kullanıcı adı/şifre gerektirmez; sızıntı riski düşüktür. Sunucu veya sabit IP kullanan ortamlar için idealdir.

| Avantaj | Dezavantaj |
|---------|------------|
| Şifre sızıntısı yok | Dinamik IP'ler için uygun değil |
| Basit yapılandırma | Her yeni IP için whitelist güncellemesi |

### Kullanıcı Adı / Şifre

**Kullanıcı adı ve şifre** ile kimlik doğrulama yaygındır. Her istekte veya bağlantıda kimlik bilgileri gönderilir. Dinamik IP'li kullanıcılar için uygundur.

| Avantaj | Dezavantaj |
|---------|------------|
| Dinamik IP desteği | Kimlik bilgisi sızıntı riski |
| Esnek kullanım | Güçlü şifre ve güvenli depolama gerekir |

### Hibrit Yaklaşım

Bazı sağlayıcılar hem IP whitelist hem kullanıcı adı/şifre sunar. Sunucu için whitelist, mobil için kullanıcı adı/şifre kullanılabilir.

---

## Sıkça Sorulan Sorular

### Ücretsiz proxy güvenli mi?

Genellikle hayır. Ücretsiz proxy'ler veri kaydı, MITM saldırıları ve malware riski taşır. Hassas işlemler veya ticari kullanım için ücretli, güvenilir sağlayıcı kullanın.

### Elite proxy nasıl test edilir?

`X-Forwarded-For`, `Via` gibi başlıkların hedef sunucuya iletilmediğini kontrol edin. ipleak.net veya benzeri sitelerle gerçek IP sızıntısı olmadığını doğrulayın.

### DNS sızıntısı neden tehlikeli?

DNS sorguları ziyaret ettiğiniz sitelerin listesini içerir. Sızıntı varsa ISP veya üçüncü taraflar bu bilgiyi görebilir. Proxy ile anonimlik amacınız zayıflar.

### Proxy ve VPN arasındaki güvenlik farkı nedir?

VPN tüm cihaz trafiğini şifreler ve tünel üzerinden yönlendirir. Proxy genellikle uygulama bazlıdır. Her ikisi de güvenilir sağlayıcı ile kullanıldığında güvenli olabilir; VPN genelde daha kapsamlı koruma sunar.

### ProxyTurk güvenlik özellikleri nelerdir?

[ProxyTurk](https://proxyturk.com) SSL şifreleme ve DDoS koruması sunar. Güvenilir altyapı ve Türkiye odaklı ISP proxy seçenekleri ile e-ticaret, reklam doğrulama ve web scraping için önerilir.

---

## Kaynaklar ve İleri Okuma

- [ProxyTurk — Güvenli Proxy Hizmeti](https://proxyturk.com)
- [Proxy Sözlüğü](/docs/tr/proxy-sozlugu.md)
- [Proxy Türleri Rehberi](/docs/tr/proxy-turleri.md)
- [Türkiye Proxy Rehberi](/docs/tr/turkiye-proxy-rehberi.md)
