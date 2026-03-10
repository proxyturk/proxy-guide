# C# Proxy Examples

Bu klasör, C# ve .NET'te HttpClient ile proxy kullanımını gösteren örnek kodlar içerir.

## Gereksinimler

- .NET 6.0 veya üzeri
- Proxy credentials ([proxyturk.com](https://proxyturk.com)'dan alabilirsiniz)

## Dosyalar

| Dosya | Açıklama |
|-------|----------|
| `HttpClientProxy.cs` | HttpClient ile HTTP proxy kullanımı |

## Not: SOCKS5 Desteği

.NET'in yerleşik `WebProxy` sınıfı yalnızca HTTP/HTTPS proxy'leri destekler. SOCKS5 proxy kullanmak için şu alternatifleri değerlendirebilirsiniz:

- [SocksSharp](https://www.nuget.org/packages/SocksSharp/) - SOCKS4/5 desteği
- [Titanium.Web.Proxy](https://www.nuget.org/packages/Titanium.Web.Proxy/) - HTTP proxy
- [System.Net.Http.Socks](https://www.nuget.org/packages/System.Net.Http.Socks) - SOCKS desteği

## Çalıştırma

```bash
dotnet run
```

## Build

```bash
dotnet build
```

## Proxy Credentials

Proxy kimlik bilgilerinizi [ProxyTurk](https://proxyturk.com) üzerinden edinebilirsiniz.
