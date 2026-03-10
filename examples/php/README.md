# PHP Proxy Examples

Bu klasör, PHP'de cURL ve Guzzle ile proxy kullanımını gösteren örnek kodlar içerir.

## Gereksinimler

- PHP 7.4 veya üzeri
- cURL extension (PHP ile birlikte gelir)
- Guzzle HTTP (composer ile kurulur)
- Proxy credentials ([proxyturk.com](https://proxyturk.com)'dan alabilirsiniz)

## Kurulum

```bash
composer install
```

## Dosyalar

| Dosya | Açıklama |
|-------|----------|
| `curl_proxy.php` | cURL ile HTTP ve SOCKS5 proxy kullanımı |
| `guzzle_proxy.php` | Guzzle HTTP client ile proxy kullanımı |

## Çalıştırma

### cURL ile Proxy

```bash
php curl_proxy.php
```

### Guzzle ile Proxy

```bash
php guzzle_proxy.php
```

## Proxy Credentials

Proxy kimlik bilgilerinizi [ProxyTurk](https://proxyturk.com) üzerinden edinebilirsiniz.
