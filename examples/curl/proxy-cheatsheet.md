# cURL Proxy Cheatsheet

cURL ile proxy kullanımı için kapsamlı rehber. Proxy kimlik bilgilerinizi [ProxyTurk](https://proxyturk.com)'dan alabilirsiniz.

## Temel HTTP Proxy

```bash
# Basit HTTP proxy
curl -x http://host:port https://example.com

# Alternatif sözdizimi (--proxy)
curl --proxy http://host:port https://example.com
```

## Kimlik Doğrulamalı Proxy

```bash
# Kullanıcı adı ve şifre ile
curl -x http://user:pass@host:port https://example.com

# Özel karakterler içeren şifreler için URL encode gerekebilir
curl -x "http://user:pass%40word@host:port" https://example.com
```

## SOCKS5 Proxy

```bash
# SOCKS5 proxy (kimlik doğrulamasız)
curl --socks5 host:port https://example.com

# SOCKS5 kimlik doğrulamalı
curl --socks5 user:pass@host:port https://example.com

# SOCKS5-hostname (DNS çözümlemesi proxy üzerinden)
curl --socks5-hostname host:port https://example.com
```

## HTTPS Proxy

```bash
# HTTPS proxy (CONNECT yöntemi)
curl -x https://host:port https://example.com

# Kimlik doğrulamalı HTTPS proxy
curl -x https://user:pass@host:port https://example.com
```

## Aynı Proxy ile Birden Fazla İstek

```bash
# Her istekte proxy belirtmek yerine environment variable kullanın
export HTTP_PROXY=http://user:pass@host:port
export HTTPS_PROXY=http://user:pass@host:port

curl https://example.com
curl https://api.example.com
```

## Proxy ile Özel Header'lar

```bash
curl -x http://host:port https://example.com \
  -H "User-Agent: MyApp/1.0" \
  -H "Authorization: Bearer token123"
```

## Proxy ile Dosya İndirme

```bash
# Dosya indirme
curl -x http://user:pass@host:port -o output.zip https://example.com/file.zip

# İlerleme göstergesi ile
curl -x http://user:pass@host:port -# -O https://example.com/file.zip
```

## Proxy Bağlantısını Test Etme

```bash
# IP adresinizi kontrol edin (proxy üzerinden çıkış IP'si)
curl -x http://user:pass@host:port https://httpbin.org/ip

# Verbose mod ile debug
curl -v -x http://user:pass@host:port https://httpbin.org/ip
```

## Verbose Mod (Debug)

```bash
# Detaylı çıktı ile proxy bağlantısını izleyin
curl -v -x http://user:pass@host:port https://example.com

# Daha fazla detay (-vv veya -vvv)
curl -vv -x http://user:pass@host:port https://example.com
```

## Environment Variables

| Değişken | Açıklama |
|----------|----------|
| `HTTP_PROXY` | HTTP istekleri için proxy |
| `HTTPS_PROXY` | HTTPS istekleri için proxy |
| `ALL_PROXY` | Tüm protokoller için proxy |
| `NO_PROXY` | Proxy kullanılmayacak host listesi |

```bash
# Proxy ayarlama
export HTTP_PROXY=http://user:pass@host:port
export HTTPS_PROXY=http://user:pass@host:port

# Belirli host'lar için proxy'yi atla
export NO_PROXY=localhost,127.0.0.1,.internal.company.com

# Proxy'yi kaldırma
unset HTTP_PROXY HTTPS_PROXY
```

## Belirli Host'lar İçin Proxy'yi Atlama

```bash
# NO_PROXY ile
export NO_PROXY=localhost,127.0.0.1,*.local
curl https://example.com  # proxy kullanır
curl http://localhost    # proxy kullanmaz

# noproxy parametresi (cURL 7.52+)
curl -x http://proxy:port --noproxy "localhost,127.0.0.1" https://example.com
```

## Özet Tablo

| Proxy Tipi | Komut |
|------------|-------|
| HTTP | `curl -x http://host:port URL` |
| HTTP + Auth | `curl -x http://user:pass@host:port URL` |
| SOCKS5 | `curl --socks5 host:port URL` |
| SOCKS5 + Auth | `curl --socks5 user:pass@host:port URL` |
| HTTPS | `curl -x https://host:port URL` |
| Verbose | `curl -v -x proxy URL` |

---

**Proxy Credentials:** [ProxyTurk](https://proxyturk.com) üzerinden proxy kimlik bilgilerinizi edinebilirsiniz.
