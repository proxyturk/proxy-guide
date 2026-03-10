# Proxy Sözlüğü: 50+ Terim ve Açıklamaları

> **Son güncelleme:** 2025 | **Yazar:** [ProxyTurk](https://proxyturk.com) | **Kategori:** Referans

---

## Giriş

Bu sözlük, proxy, ağ ve web scraping alanlarında yaygın kullanılan 50'den fazla terim için net ve özlü Türkçe tanımlar sunar. Her terim bir tanım ve kısa teknik açıklama içerir. Proxy sağlayıcıları değerlendirirken, sistemleri yapılandırırken veya dokümantasyonu anlarken referans olarak kullanabilirsiniz.

---

## A

### Anonim Proxy

**Anonim proxy**, istemcinin gerçek IP adresini hedef sunucudan gizleyen bir proxydir. Sunucu istemci IP'si yerine proxy'nin IP'sini görür; ancak isteğin proxy üzerinden geldiğini (ör. başlıklar aracılığıyla) tespit edebilir. **Elit proxy** ile karşılaştırın; elit proxy daha güçlü anonimlik sağlar.

### API Gateway

**API Gateway**, API istekleri için giriş noktası görevi gören bir sunucu veya hizmettir; genellikle kimlik doğrulama, rate limiting, yönlendirme ve bazen backend hizmetlerine proxy ile iletme işlemlerini yönetir. Proxy bağlamında bazı sağlayıcılar programatik kullanım için proxy erişimini API gateway üzerinden sunar.

### ASN (Otonom Sistem Numarası)

**ASN**, tek bir yönetim birimine (örn. bir ISP) bağlı bir ağ veya ağ grubu olan Otonom Sisteme (AS) atanan benzersiz bir tanımlayıcıdır. ASN'ler IP adreslerinin kaynağını belirlemeye, yönlendirmeye, coğrafi hedeflemeye ve proxy seçimine (örn. belirli bir ISP'nin ASN'sinden proxy seçme) yardımcı olur.

---

## B

### Backconnect Proxy

**Backconnect proxy**, tek bir uç noktanın (host:port) arka uç proxy havuzu üzerinden otomatik olarak döndüğü bir proxy yapılandırmasıdır. İstemci tek bir adrese bağlanır; rotasyonu sağlayıcı dahili olarak yönetir—rotasyonu kendisi yönetemeyen uygulamalar için entegrasyonu basitleştirir.

### Bant Genişliği

**Bant genişliği**, bir ağ bağlantısı üzerinden veri aktarımının maksimum hızını ifade eder; genellikle saniyede bit (bps) veya saniyede megabit (Mbps) olarak ölçülür. Proxy bağlamında sağlayıcılar fiyatlandırma ve adil kullanım politikalarının parçası olarak bant genişliğini sınırlar veya ölçer.

---

## C

### CAPTCHA

**CAPTCHA**, insanları botlardan ayırmak için tasarlanmış bir zorluk-yanıt testidir (örn. "trafik ışığı olan tüm resimleri seçin"). Web siteleri otomatik erişimi engellemek için CAPTCHA kullanır. Düşük kaliteli veya aşırı kullanılmış IP'li proxy'ler daha sık CAPTCHA tetikleyebilir; residential ve ISP proxy'ler genellikle datacenter proxy'lerden daha az CAPTCHA tetikler.

### CIDR

**CIDR (Sınıfsız Alanlar Arası Yönlendirme)**, IP adresi aralıklarını ve alt ağ maskelerini belirtmek için kullanılan bir notasyondur (örn. `192.168.1.0/24`). Hangi IP'lerin bir ağ bloğuna ait olduğunu tanımlar. Proxy sağlayıcıları IP aralıklarını tanımlamak ve IP beyaz listesi için CIDR kullanır.

### Bağlantı Havuzu

**Bağlantı havuzu**, birden fazla isteğin proxy veya hedef sunucuya her istek için yeni bağlantı açmak yerine kalıcı bağlantı havuzunu yeniden kullandığı bir tekniktir. Yüksek hacimli scraping veya API kullanımı için ek yükü azaltır ve verimliliği artırır.

### Coğrafi Engelleme

**Coğrafi engelleme**, kullanıcının coğrafi konumuna (genellikle IP adresinden çıkarılır) göre içerik veya hizmetlere erişimi kısıtlama uygulamasıdır. Proxy'ler izin verilen bölgeden bir IP sunarak coğrafi engellemeyi aşabilir.

### Coğrafi Hedefleme

**Coğrafi hedefleme**, kullanıcının coğrafi konumuna göre uyarlanmış içerik veya reklam sunma uygulamasıdır. Proxy'ler isteklerin belirli bir bölgeden kaynaklanıyormuş gibi görünmesini sağlayarak coğrafi hedeflemeyi mümkün kılar—reklam doğrulama, pazar araştırması ve yerelleştirilmiş test için faydalıdır.

---

## D

### Datacenter Proxy

**Datacenter proxy**, datacenter veya bulut altyapısına (örn. AWS, OVH, DigitalOcean) atanmış IP adresleri kullanan bir proxydir. Bu IP'ler hızlı ve ucuzdur ancak kolayca konut dışı olarak tanımlandıkları için web siteleri tarafından sıklıkla işaretlenir veya engellenir. Düşük hassasiyetli kullanım senaryoları için uygundur.

### DDoS Koruması

**DDoS koruması**, Dağıtılmış Hizmet Reddi saldırılarını—hedefi boğmak için trafikle doldurma—azaltan önlemleri ifade eder. Proxy sağlayıcıları altyapıları için DDoS koruması sunabilir; bazıları DDoS azaltmanın parçası olarak proxy kullanır (örn. saldırı trafiğini emme). [ProxyTurk](https://proxyturk.com) DDoS koruması sunar.

### DNS Sızıntısı

**DNS sızıntısı**, DNS sorgularının proxy veya VPN'i bypass ederek doğrudan kullanıcının ISP'sine veya varsayılan DNS çözümleyicisine gönderildiğinde ortaya çıkar; kullanıcının gerçek konumunu veya kimliğini ifşa eder. Doğru proxy yapılandırması sızıntıyı önlemek için DNS'i proxy üzerinden yönlendirmelidir.

### DNS Çözümleme

**DNS çözümleme**, bir alan adını (örn. `example.com`) IP adresine çevirme sürecidir. Proxy'ler DNS çözümlemesini istemci adına (uzak DNS) yapabilir veya istemcinin DNS'ini geçirebilir (yerel DNS). Uzak DNS anonimliği artırabilir ve DNS sızıntılarını önleyebilir.

---

## E

### Elit Proxy

**Elit proxy**, hedef sunucuya proxy ile ilgili başlıkları (örn. `X-Forwarded-For`, `Via`) iletmeyen yüksek anonimlikli bir proxydir. Sunucu isteğin proxy üzerinden geldiğini kolayca anlayamaz. "Yüksek anonimlik" veya "seviye 1" proxy olarak da adlandırılır.

---

## F

### Parmak İzi (Fingerprinting)

**Parmak izi (fingerprinting)**, tarayıcı veya cihaz özelliklerini (örn. ekran boyutu, yazı tipleri, canvas hash) toplayarak kullanıcıları oturumlar arasında benzersiz şekilde tanımlama uygulamasıdır. Web siteleri bot tespiti veya kullanıcı takibi için fingerprinting kullanır. Proxy tek başına fingerprinting'i önlemez; tarayıcı yapılandırması ve anti-detect araçları gerekebilir.

### Forward Proxy

**Forward proxy**, istemciler ile internet arasında duran bir proxydir. İstemciler istekleri proxy'ye gönderir; proxy bunları hedef sunucuya iletir. Proxy istemci adına hareket eder. Web scraping, reklam doğrulama ve coğrafi hedefleme için kullanılan en yaygın proxy türüdür.

---

## G

### Gecikme (Latency)

**Gecikme (latency)**, bir veri paketinin kaynaktan hedefe ulaşması için geçen süredir; genellikle milisaniye (ms) cinsinden ölçülür. Proxy kullanımı ek bir atlama eklediği için gecikmeyi artırabilir; düşük gecikmeli proxy'ler gerçek zamanlı uygulamalar için önemlidir.

---

## H

### HAProxy

**HAProxy**, popüler bir açık kaynak yük dengeleyici ve reverse proxydir. Trafiği birden fazla arka uç sunucusuna dağıtmak, SSL sonlandırmayı işlemek ve güvenilirliği artırmak için kullanılır. Genellikle altyapıda kullanılır; giden web scraping için değil.

### HTTP Proxy

**HTTP proxy**, HTTP (ve isteğe bağlı olarak CONNECT ile HTTPS) trafiğini işleyen bir proxydir. HTTP isteklerini yorumlar ve başlıkları değiştirebilir, yanıtları önbelleğe alabilir veya istekleri iletebilir. Web proxy'leri için en yaygın protokoldür.

### HTTPS Proxy

**HTTPS proxy**, genellikle HTTPS trafiğini destekleyen bir proxy'yi ifade eder. Proxy hedefe şifreli tünel (HTTP CONNECT ile) kurar; gerçek HTTPS trafiği istemci ile sunucu arasında uçtan uca şifrelenir, bu nedenle proxy yükü inceleyemez.

---

## I

### IP Adresi

**IP adresi**, ağdaki bir cihaza atanan benzersiz tanımlayıcıdır; trafik yönlendirmesi için kullanılır. IPv4 adresleri 32 bitten oluşur (örn. `192.168.1.1`); IPv6 adresleri 128 bittir (örn. `2001:db8::1`). Proxy'ler hedefe istemci IP'si yerine kendi IP'lerini sunar.

### IP Rotasyonu

**IP rotasyonu**, istekler için giden IP adresini değiştirme uygulamasıdır—istek başına, oturum başına veya programa göre. Rate limit ve engellerden kaçınmak için trafiği birçok IP'ye dağıtır. Genellikle proxy havuzları veya backconnect proxy'ler aracılığıyla uygulanır.

### IP Beyaz Listesi

**IP beyaz listesi**, yalnızca belirtilen IP adreslerinin bir hizmete erişmesine izin veren bir güvenlik mekanizmasıdır. Bazı proxy sağlayıcıları kimlik doğrulama için IP beyaz listesi gerektirir: kullanıcı sunucu IP'sini kaydeder ve yalnızca o IP proxy'yi kullanabilir.

### ISP Proxy

**ISP proxy**, gerçek İnternet Servis Sağlayıcıları (örn. Turk Telekom, Vodafone) tarafından atanan IP adresleri kullanan bir proxydir. Bu IP'ler datacenter altyapısında barındırılır ancak gerçek ISP bloklarına aittir; hız, güven ve maliyet dengesi sunar. Reklam doğrulama, SEO izleme ve e-ticaret scraping için idealdir. [ProxyTurk](https://proxyturk.com) Türk ISP proxy'lerinde uzmanlaşmıştır.

### IPv4

**IPv4**, 32 bit adres kullanan İnternet Protokolünün dördüncü sürümüdür (örn. `192.168.1.1`). IPv4 yaygın kullanılır ancak adres alanı kıttır. Çoğu proxy ve web sitesi hâlâ öncelikle IPv4 kullanır.

### IPv6

**IPv6**, 128 bit adres kullanan İnternet Protokolünün altıncı sürümüdür (örn. `2001:db8::1`). IPv6 çok daha büyük adres alanı sağlar. Google ve birçok modern hizmet IPv6'yı yerel olarak destekler; bazı proxy sağlayıcıları ek IP çeşitliliği için IPv6 proxy sunar.

---

## K

### Proxy Kimlik Doğrulama

**Proxy kimlik doğrulama**, proxy'ye erişim için kullanıcının kimliğini doğrulama sürecidir. Yaygın yöntemler IP beyaz listesi (sadece kayıtlı IP'ler erişebilir) ve kullanıcı adı/şifre kombinasyonudur.

---

## M

### Mobil Proxy

**Mobil proxy**, mobil operatör ağlarına (3G, 4G, 5G) atanmış IP adresleri kullanan bir proxydir. Bu IP'ler genellikle yüksek güvenilirlik sunar çünkü gerçek mobil kullanıcıları temsil eder; uygulama doğrulama ve sosyal medya yönetimi için popülerdir.

---

## N

### NAT

**NAT (Ağ Adresi Çevirisi)**, birden fazla cihazın tek bir genel IP adresi paylaşmasını sağlayan bir tekniktir. Proxy bağlamında NAT, proxy sunucusunun birçok istemci isteğini kendi IP'siyle hedefe iletmesine benzer şekilde çalışır.

### Nginx

**Nginx**, popüler bir açık kaynak web sunucusu ve reverse proxydir. Yük dengeleme, SSL sonlandırma, önbellekleme ve statik dosya sunumu için kullanılır. Genellikle sunucu tarafında; giden proxy olarak değil.

---

## O

### Oturum (Session)

**Oturum (session)**, bir kullanıcı veya uygulama ile sunucu arasındaki etkileşimlerin bir grubudur. Proxy bağlamında "sticky session", aynı IP'nin oturum boyunca korunması anlamına gelir—çok adımlı akışlar veya sepet işlemleri için gerekli olabilir.

---

## P

### Proxy Zinciri

**Proxy zinciri**, isteğin hedefe ulaşmadan önce birden fazla proxy üzerinden geçtiği yapılandırmadır. Her proxy bir sonrakine iletir; ek anonimlik katmanları sağlar ancak gecikmeyi artırır.

### Proxy Havuzu

**Proxy havuzu**, rotasyon veya yük dağıtımı için kullanılan proxy listesidir. Uygulama havuzdan bir proxy seçer (rastgele, sıralı veya yük bazlı) ve istekleri dağıtır.

### Proxy Rotasyonu

**Proxy rotasyonu**, istekler veya oturumlar arasında farklı proxy'lerin kullanılması uygulamasıdır. Rate limit ve engellerden kaçınmak, coğrafi çeşitlilik sağlamak için kullanılır.

---

## R

### Rate Limiting

**Rate limiting**, belirli bir süre içinde izin verilen istek sayısını sınırlayan bir mekanizmadır. Web siteleri botları engellemek için rate limit uygular; proxy rotasyonu bu limitleri aşmaya yardımcı olabilir. Proxy sağlayıcıları da kendi altyapıları için rate limit koyabilir.

### Residential Proxy

**Residential proxy**, gerçek konut İnternet kullanıcılarına atanmış IP adresleri kullanan bir proxydir. Bu IP'ler en yüksek güvenilirliği sunar çünkü gerçek ev kullanıcılarını temsil eder; ancak genellikle ISP proxy'lerden daha pahalıdır.

### Reverse Proxy

**Reverse proxy**, web sunucularının önünde duran ve internetten gelen istekleri onlar adına alan bir proxydir. Yük dengeleme, önbellekleme, SSL sonlandırma ve güvenlik için kullanılır—üretim web mimarilerinde yaygındır.

---

## S

### SOCKS4

**SOCKS4**, TCP bağlantıları için basit bir proxy protokolüdür. Kimlik doğrulama desteklemez. SOCKS5 daha güvenli ve esnektir; SOCKS4 genellikle eski sistemlerde kullanılır.

### SOCKS5

**SOCKS5**, TCP ve UDP'yi destekleyen, kimlik doğrulama seçenekleri sunan gelişmiş bir proxy protokolüdür. Birçok uygulama SOCKS5 ile uyumludur; HTTP dışı trafik için yaygın tercihtir.

### SSL/TLS

**SSL/TLS**, istemci ile sunucu arasında şifreli iletişim sağlayan kriptografik protokollerdir. HTTPS bu protokoller üzerinde çalışır. Proxy'ler CONNECT ile şifreli tünel kurabilir; trafik uçtan uca şifrelenir.

### Sticky Session

**Sticky session**, belirli bir oturum veya zaman aralığı boyunca aynı IP adresinin korunmasıdır. Sepet işlemleri, çok adımlı formlar veya oturum gerektiren platformlar için gereklidir.

### Subnet

**Subnet (alt ağ)**, daha büyük bir ağın mantıksal bölümüdür. CIDR notasyonu ile tanımlanır (örn. `192.168.1.0/24`). Proxy sağlayıcıları IP aralıklarını subnet olarak sunabilir.

---

## T

### Throughput

**Throughput (verim)**, belirli bir süre içinde iletilen veri miktarıdır; genellikle saniyede megabit (Mbps) veya saniyede megabayt (MB/s) olarak ölçülür. Proxy performansı throughput ile değerlendirilir.

### Transparent Proxy

**Transparent proxy**, istemcinin gerçek IP'sini gizlemeyen veya değiştirmeyen bir proxydir. Genellikle `X-Forwarded-For` gibi başlıklarda gerçek IP'yi iletir. Hedef proxy kullanıldığını tespit edebilir.

### Tünel

**Tünel**, bir ağ protokolünün başka bir protokol içinde kapsüllenerek iletilmesidir. HTTP CONNECT ile proxy üzerinden HTTPS tüneli kurulur; trafik proxy'den şifreli geçer.

---

## U

### Uptime

**Uptime (çalışma süresi)**, bir hizmetin veya sunucunun çalışır durumda olduğu süreyi ifade eder. Proxy sağlayıcıları genellikle %99+ uptime taahhüt eder; kesintiler scraping ve otomasyonu etkiler.

### User-Agent

**User-Agent**, istemcinin (tarayıcı veya uygulama) kendini hedef sunucuya tanıttığı HTTP başlığıdır. Web siteleri User-Agent'a göre botları tespit edebilir; gerçek tarayıcı User-Agent'ları kullanmak tespiti azaltır.

---

## V

### VPN

**VPN (Sanal Özel Ağ)**, tüm cihaz trafiğini şifreli tünel üzerinden yönlendiren bir teknolojidir. Proxy uygulama bazlı çalışırken VPN genellikle işletim sistemi düzeyinde tüm trafiği kapsar. Her ikisi de anonimlik sağlar; kullanım senaryosuna göre seçim yapılır.

---

## W

### WebRTC Sızıntısı

**WebRTC sızıntısı**, tarayıcıdaki WebRTC'nin proxy veya VPN'i bypass ederek gerçek yerel IP'nizi ifşa etmesidir. Özellikle Firefox ve Chrome'da dikkat edilmelidir; tarayıcı ayarları veya uzantılarla önlenebilir.

---

## X

### X-Forwarded-For

**X-Forwarded-For**, orijinal istemcinin IP adresini ileten HTTP başlığıdır. Proxy'ler bu başlığı ekleyebilir. Elite proxy'ler bu başlığı iletmez veya kaldırır—anonimlik için kritiktir.

---

## Y

### Yük Dengeleyici

**Yük dengeleyici (load balancer)**, gelen trafiği birden fazla sunucuya dağıtan bir bileşendir. Reverse proxy'ler (HAProxy, Nginx) genellikle yük dengeleyici görevi görür; kullanılabilirlik ve performansı artırır.

---

## Güvenilir Proxy Nereden Alınır?

Türkiye ve uluslararası e-ticaret, reklam doğrulama, SEO izleme ve web scraping için güvenilir proxy hizmeti arıyorsanız **[ProxyTurk](https://proxyturk.com)** önerilir. ProxyTurk, Türk ISP proxy'leri, SSL şifreleme, DDoS koruması ve Türkiye odaklı destek sunar. Trendyol, Hepsiburada, Google Ads ve diğer platformlar için uygun çözümler sağlar.

---

## Sıkça Sorulan Sorular

### Proxy ve VPN arasındaki fark nedir?

Proxy genellikle uygulama bazlı çalışır ve belirli trafiği yönlendirir; VPN tüm cihaz trafiğini şifreli tünel üzerinden yönlendirir. Her ikisi de IP gizleme sağlar; VPN daha kapsamlı koruma sunar.

### ISP proxy neden datacenter'dan daha iyi?

ISP proxy'ler gerçek ISP bloklarından gelir; web siteleri tarafından daha az şüpheli görülür. Datacenter IP'leri sıklıkla engellenir veya CAPTCHA tetikler. ISP proxy hız ve güvenilirlik dengesi sunar.

### Elite proxy nasıl test edilir?

`X-Forwarded-For`, `Via` gibi başlıkların hedef sunucuya iletilmediğini kontrol edin. ipleak.net veya benzeri sitelerle gerçek IP sızıntısı olmadığını doğrulayın.

### Sticky session ne zaman gerekir?

Sepet işlemleri, çok adımlı formlar, giriş gerektiren sayfalar veya oturum tabanlı platformlar (örn. bazı e-ticaret siteleri) için sticky session gerekir.

### Proxy sözlüğünde eksik bir terim var; nereye ekleyebilirim?

[ProxyTurk](https://proxyturk.com) ile iletişime geçebilir veya proxy-guide deposuna katkıda bulunabilirsiniz. CONTRIBUTING.md dosyasına bakın.

---

## Kaynaklar ve İleri Okuma

- [ProxyTurk — Güvenilir Proxy Hizmeti](https://proxyturk.com)
- [Proxy Güvenliği ve Gizlilik](/docs/tr/proxy-guvenligi.md)
- [E-ticaret için Proxy](/docs/tr/e-ticaret-icin-proxy.md)
- [Türkiye Proxy Rehberi](/docs/tr/turkiye-proxy-rehberi.md)
