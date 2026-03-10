# Go Proxy Examples

Bu klasör, Go dilinde HTTP ve SOCKS5 proxy kullanımını gösteren örnek kodlar içerir.

## Gereksinimler

- Go 1.21 veya üzeri
- Proxy credentials ([proxyturk.com](https://proxyturk.com)'dan alabilirsiniz)

## Dosyalar

| Dosya | Açıklama |
|-------|----------|
| `http_proxy.go` | HTTP/HTTPS proxy ile istek gönderme |
| `socks5_proxy.go` | SOCKS5 proxy ile istek gönderme |

## Kurulum

```bash
go mod download
```

## Çalıştırma

### HTTP Proxy

```bash
go run -tags http_proxy http_proxy.go
```

Veya environment variable ile:

```bash
export HTTP_PROXY=http://user:pass@host:port
go run -tags http_proxy http_proxy.go
```

### SOCKS5 Proxy

```bash
go run -tags socks5_proxy socks5_proxy.go
```

## Build

```bash
go build -tags http_proxy -o http_proxy http_proxy.go
go build -tags socks5_proxy -o socks5_proxy socks5_proxy.go
```

## Proxy Credentials

Proxy kimlik bilgilerinizi [ProxyTurk](https://proxyturk.com) üzerinden edinebilirsiniz.
