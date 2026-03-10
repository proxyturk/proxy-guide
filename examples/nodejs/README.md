# Node.js Proxy Examples

> Get your proxy credentials at [https://proxyturk.com](https://proxyturk.com)

Bu depo, ProxyTurk proxy'leri ile Node.js uygulamalarında HTTP, HTTPS ve SOCKS5 proxy kullanımını gösteren çalıştırılabilir örnekler içerir.

## Kurulum

```bash
npm install
```

## Örnek Dosyalar

| Dosya | Açıklama | Bağımlılıklar |
|-------|----------|---------------|
| `axios-proxy.js` | Axios ile HTTP/HTTPS/SOCKS5 proxy kullanımı, IP doğrulama | axios, https-proxy-agent, socks-proxy-agent |
| `node-fetch-proxy.mjs` | node-fetch v3 (ESM) ile proxy üzerinden istekler, paralel istekler | node-fetch, https-proxy-agent, socks-proxy-agent |
| `puppeteer-proxy.js` | Puppeteer ile tarayıcı otomasyonu, proxy ile ekran görüntüsü | puppeteer |
| `playwright-proxy.js` | Playwright ile Chromium/Firefox/WebKit proxy desteği | playwright |

## Kullanım

Her örnek dosyası bağımsız çalıştırılabilir. Proxy bilgilerinizi environment variable veya dosya içinde güncelleyin:

```bash
# Axios örneği
node axios-proxy.js

# node-fetch örneği (ESM)
node node-fetch-proxy.mjs

# Puppeteer örneği (Chrome indirir)
node puppeteer-proxy.js

# Playwright örneği (npx playwright install gerekebilir)
node playwright-proxy.js
```

## Proxy Formatı

Proxy bilgilerinizi ProxyTurk panelinden alabilirsiniz. Örnek format:

- **HTTP/HTTPS:** `http://username:password@host:port`
- **SOCKS5:** `socks5://username:password@host:port`

## Lisans

MIT © [ProxyTurk](https://proxyturk.com)
