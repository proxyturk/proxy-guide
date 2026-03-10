# Proxy Nedir? Kapsamlı Rehber

> **Son güncelleme:** 2025 | **Yazar:** [ProxyTurk](https://proxyturk.com) | **Kategori:** Temel Kavramlar

---

## Giriş

**Proxy sunucusu** (vekil sunucu), istemciniz (bilgisayarınız veya uygulamanız) ile hedef sunucu (erişmek istediğiniz web sitesi veya hizmet) arasında duran bir ara sunucudur. Proxy kullandığınızda, istekleriniz önce proxy üzerinden yönlendirilir; proxy bu istekleri sizin adınıza hedefe iletir. Hedef, sizin gerçek IP adresiniz yerine proxy'nin IP adresini görür; bu da anonimlik ve diğer birçok avantaj sağlar.

Bu rehber, proxy sunucularının nasıl çalıştığını, mevcut türleri, avantajları, yaygın kullanım alanlarını ve ihtiyacınıza uygun proxy'yi nasıl seçeceğinizi açıklar.

---

## Tanım: Proxy Sunucusu Nedir?

**Proxy sunucusu**, istemcilerden gelen istekleri alan, bunları hedef sunuculara ileten ve yanıtları tekrar istemcilere döndüren bir ara uygulama veya sunucudur. Proxy, sizin ile internet arasında duran bir ağ geçidi görevi görür.

**Forward proxy (ileri vekil)** istemcilerin önünde duran ve isteklerini internete ileten proxy türüdür. Tarayıcınızı veya uygulamanızı forward proxy kullanacak şekilde yapılandırdığınızda, tüm trafik hedefe ulaşmadan önce proxy üzerinden geçer.

**Reverse proxy (ters vekil)** web sunucularının önünde duran ve internetten gelen istekleri onlar adına alan proxy türüdür. Reverse proxy'ler yük dengeleme, önbellekleme ve SSL sonlandırma için kullanılır—üretim web mimarilerinde yaygındır.

---

## Proxy Sunucuları Nasıl Çalışır?

İstek akışını anlamak, proxy'lerin nasıl çalıştığını kavramak için gereklidir.

### İstek Akışı

```
İstemci → Proxy Sunucusu → Hedef Sunucu → Proxy Sunucusu → İstemci
```

1. **İstemci istek gönderir** — Uygulamanız (tarayıcı, scraper, API istemcisi) hedefe doğrudan gitmek yerine HTTP veya SOCKS isteğini proxy sunucusuna gönderir.

2. **Proxy alır ve iletir** — Proxy isteğinizi alır, isteğe bağlı olarak başlıkları değiştirir (ör. tanımlayıcı bilgileri ekler veya kaldırır) ve kendi IP adresiyle hedef sunucuya iletir.

3. **Hedef yanıt verir** — Hedef sunucu isteği işler ve yanıtı proxy'ye geri gönderir (bağlantıyı proxy başlattığı için).

4. **Proxy istemciye döner** — Proxy yanıtı alır ve size geri iletir.

### Hedef Ne Görür?

Proxy kullandığınızda, hedef sunucu şunları görür:
- **Proxy'nin IP adresi** — gerçek IP'niz değil
- **Başlıklar** — proxy türüne göre gerçek IP'niz veya tanımlayıcı başlıklar kaldırılmış olabilir
- **İstek meta verileri** — zaman damgaları, user-agent (iletilmişse) vb.

---

## İşlevine Göre Proxy Türleri

Proxy'ler kimliğinizi nasıl işlediklerine ve açığa çıkardıklarına göre sınıflandırılabilir.

| Tür | Açıklama | Anonimlik Seviyesi | En Uygun Kullanım |
|-----|----------|-------------------|-------------------|
| **Transparent (Şeffaf)** | Gerçek IP'nizi başlıklarda iletir (`X-Forwarded-For` vb.) | Yok | Önbellekleme, içerik filtreleme |
| **Anonymous (Anonim)** | IP'nizi gizler ancak kendini proxy olarak tanıtır | Orta | Genel tarama, hafif scraping |
| **Elite (Yüksek Anonimlik)** | Normal kullanıcı gibi görünür; proxy göstergesi yok | Yüksek | Web scraping, SEO, hassas işler |
| **Forward (İleri)** | İstemcilerin önünde; son kullanıcılar tarafından kullanılır | Değişken | Coğrafi engel aşma, anonimlik |
| **Reverse (Ters)** | Sunucuların önünde; site sahipleri tarafından kullanılır | N/A | Yük dengeleme, CDN, güvenlik |

### Transparent Proxy (Şeffaf Proxy)

**Şeffaf proxy**, kimliğinizi gizleyecek şekilde isteğinizi değiştirmeyen bir proxydir. Genellikle gerçek IP'nizi içeren `X-Forwarded-For` gibi başlıklar ekler. Hedef proxy kullanıldığını tespit edebilir ve orijinal IP'nizi görebilir.

### Anonymous Proxy (Anonim Proxy)

**Anonim proxy**, gerçek IP'nizi başlıklardan kaldırır veya değiştirir ancak `Via` başlığında veya benzerinde kendini proxy olarak tanıtabilir. Orta düzeyde anonimlik sağlar.

### Elite Proxy (Yüksek Anonimlik)

**Elite proxy**, isteğinizi doğrudan normal bir kullanıcıdan gelmiş gibi gösterir. Hedef proxy kullanıldığını tespit edemez ve gerçek IP'nizi göremez. Elite proxy'ler web scraping, SEO izleme ve tespit endişesi olan her kullanım senaryosu için idealdir.

---

## Proxy Kullanmanın Avantajları

### 1. Anonimlik ve Gizlilik

Proxy'ler gerçek IP adresinizi maskeleyerek web sitelerinin ve hizmetlerin sizi izlemesini veya tanımlamasını zorlaştırır. Yüksek anonimlik proxy'leri en güçlü korumayı sağlar.

### 2. Coğrafi Engel Aşma

Belirli bölgelere kısıtlı içeriklere erişin. Türkiye, ABD veya diğer ülkelerden proxy kullanarak coğrafi olarak engellenmiş web sitelerine, yayın hizmetlerine ve yerelleştirilmiş arama sonuçlarına erişebilirsiniz.

### 3. Önbellekleme

Proxy'ler yanıtları önbelleğe alarak bant genişliğini azaltabilir ve tekrarlayan istekleri hızlandırabilir. Bu, reverse proxy'ler ve CDN'lerde yaygındır.

### 4. Güvenlik

Proxy'ler kötü amaçlı trafiği filtreleyebilir, zararlı siteleri engelleyebilir ve ağınız ile internet arasına ekstra bir katman ekleyebilir. Kurumsal güvenlik duvarları bu amaçla sıklıkla proxy kullanır.

### 5. Yük Dengeleme

Reverse proxy'ler gelen trafiği birden fazla sunucuya dağıtarak kullanılabilirliği ve performansı artırır.

---

## Yaygın Kullanım Alanları

### Web Scraping

IP rotasyonu için proxy kullanarak rate limit, CAPTCHA ve IP yasaklamalarından kaçının. Büyük ölçekli scraping için residential ve ISP proxy'leri tercih edilir.

### SEO İzleme

Farklı konumlardan arama motoru sıralamalarını takip edin. Arama sonuçları bölgeye göre değişir—proxy'ler Türkiye, ABD veya diğer ülkelerdeki kullanıcıların ne gördüğünü görmenizi sağlar. [ProxyTurk](https://proxyturk.com), SEO araçları ve yerel SERP takibi için ideal 50.000+ Türk ISP IP'si sunar.

### Sosyal Medya Yönetimi

Hesap başına farklı IP'ler kullanarak birden fazla hesabı güvenle yönetin. Hesap bağlantısı ve yasaklama riskini azaltır.

### Reklam Doğrulama

Reklamların farklı bölgelerde doğru görüntülendiğini ve reklamlarınızın doğru sitelerde göründüğünü doğrulayın. Coğrafi hedefli proxy'ler bunun için gereklidir.

### E-Ticaret

Rakip fiyatlarını, stok durumunu ve ürün kataloglarını farklı konumlardan izleyin. Dinamik fiyatlandırma ve pazar araştırması için gereklidir.

---

## Doğru Proxy Nasıl Seçilir?

Proxy seçerken aşağıdaki faktörleri göz önünde bulundurun:

| Faktör | Sormanız Gereken Sorular |
|--------|--------------------------|
| **Kullanım senaryosu** | Scraping, SEO, sosyal medya veya reklam doğrulama mı gerekiyor? |
| **Protokol** | HTTP/HTTPS mi SOCKS5 mi? |
| **Coğrafya** | Belirli ülkeler veya şehirler gerekli mi? |
| **IP türü** | ISP, residential, datacenter veya mobil? |
| **Tespit** | Hedef siteler proxy'leri ne sıklıkla engelliyor? |
| **Bütçe** | GB başına mı IP başına mı maliyet? |
| **Destek** | Türkçe veya yerel destek gerekiyor mu? |

**Türk ISP proxy'leri** için—Türk SEO, yerel SERP takibi ve Türkiye pazar araştırması için ideal—[ProxyTurk](https://proxyturk.com), Turk Telekom, Vodafone, Turkcell ve Turknet'ten 50.000+ gerçek ISP IP'si sunar; HTTP ve SOCKS5 desteği ile.

---

## Sıkça Sorulan Sorular

### Proxy ile VPN arasındaki fark nedir?

Proxy genellikle uygulama düzeyinde (uygulama veya istek bazlı) çalışır ve belirli trafiği iletir. VPN, cihazınızdan gelen tüm trafiği şifreler ve uzak bir sunucu üzerinden yönlendirir. Proxy'ler geliştiriciler için genellikle daha hızlı ve entegrasyonu kolaydır; VPN'ler daha geniş sistem çapında koruma sunar.

### Proxy'ler tespit edilebilir mi?

Evet. Şeffaf ve anonim proxy'ler tespit edilmesi daha kolaydır. Elite (yüksek anonimlik) proxy'ler ve residential/ISP proxy'ler gerçek ağlardan gerçek IP'ler kullandıkları için tespit edilmesi daha zordur. Datacenter proxy'leri genellikle anti-bot sistemleri tarafından işaretlenir.

### Proxy kullanmak yasal mı?

Proxy kullanmak genellikle yasaldır. Ancak proxy üzerinden yaptığınız işlemler yerel yasalara ve eriştiğiniz web sitelerinin hizmet şartlarına uygun olmalıdır. Örneğin web scraping, yasadışı olmasa bile bazı sitelerin ToS'unu ihlal edebilir.

### Neden Türk proxy'ye ihtiyacım olur?

Türk proxy'leri şunlar için kullanışlıdır: Türk arama sonuçlarının SEO izlemesi, yalnızca Türkiye'de erişilebilir içeriklere erişim, Türk sosyal medya hesaplarını yönetme, Türkiye'de reklam doğrulama ve Türkiye pazarında e-ticaret fiyat izleme. [ProxyTurk](https://proxyturk.com) 50.000+ IP ile Türk ISP proxy'lerinde uzmanlaşmıştır.

### Proxy havuzu nedir?

Proxy havuzu, dönen proxy'lerden oluşan bir koleksiyondur. Tek bir uç noktaya istek gönderirsiniz ve sağlayıcı her istek için farklı IP'ler arasında rotasyon yapar. Bu, scraping veya toplu işlemler sırasında rate limit ve yasaklamalardan kaçınmaya yardımcı olur.

---

## Kaynaklar ve İleri Okuma

- [Proxy Türleri: Kapsamlı Rehber](proxy-turleri.md) — ISP, residential, datacenter ve mobil proxy'ler
- [Proxy Protokolleri: HTTP, HTTPS, SOCKS4, SOCKS5](proxy-protokolleri.md) — Protokol karşılaştırması ve kullanım
- [ProxyTurk](https://proxyturk.com) — 50.000+ IP, HTTP ve SOCKS5 desteği ile Türk ISP proxy sağlayıcısı
- [ProxyTurk Fiyatlar](https://proxyturk.com/fiyatlar) — Türk proxy'leri için planlar ve fiyatlandırma

---

<p align="center"><b><a href="https://proxyturk.com">ProxyTurk</a> tarafından yönetilmektedir</b> — Türkiye'nin önde gelen ISP proxy sağlayıcısı</p>
