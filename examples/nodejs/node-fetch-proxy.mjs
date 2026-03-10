// Get your proxy credentials at https://proxyturk.com

import fetch from 'node-fetch';
import { HttpsProxyAgent } from 'https-proxy-agent';
import { SocksProxyAgent } from 'socks-proxy-agent';

// Proxy credentials - replace with your ProxyTurk credentials
const PROXY_HOST = process.env.PROXY_HOST || 'proxy.proxyturk.com';
const PROXY_PORT = process.env.PROXY_PORT || '8080';
const PROXY_USER = process.env.PROXY_USER || 'your_username';
const PROXY_PASS = process.env.PROXY_PASS || 'your_password';

const HTTP_PROXY = `http://${PROXY_USER}:${PROXY_PASS}@${PROXY_HOST}:${PROXY_PORT}`;
const SOCKS5_PROXY = `socks5://${PROXY_USER}:${PROXY_PASS}@${PROXY_HOST}:${PROXY_PORT}`;

const IP_CHECK_URL = 'https://httpbin.org/ip';

async function fetchWithHttpProxy() {
  console.log('\n--- node-fetch with HTTP/HTTPS Proxy ---');
  const agent = new HttpsProxyAgent(HTTP_PROXY);
  try {
    const res = await fetch(IP_CHECK_URL, { agent });
    const data = await res.json();
    console.log('Proxy IP:', data.origin);
    return data.origin;
  } catch (err) {
    console.error('Error:', err.message);
    throw err;
  }
}

async function fetchWithSocks5Proxy() {
  console.log('\n--- node-fetch with SOCKS5 Proxy ---');
  const agent = new SocksProxyAgent(SOCKS5_PROXY);
  try {
    const res = await fetch(IP_CHECK_URL, { agent });
    const data = await res.json();
    console.log('SOCKS5 Proxy IP:', data.origin);
    return data.origin;
  } catch (err) {
    console.error('Error:', err.message);
    throw err;
  }
}

async function parallelRequestsThroughProxy() {
  console.log('\n--- Parallel Requests Through Proxy ---');
  const agent = new HttpsProxyAgent(HTTP_PROXY);
  const urls = [
    'https://httpbin.org/ip',
    'https://httpbin.org/headers',
    'https://httpbin.org/get',
  ];

  try {
    const results = await Promise.all(
      urls.map((url) =>
        fetch(url, { agent }).then((res) => res.json())
      )
    );
    results.forEach((data, i) => {
      console.log(`Request ${i + 1}:`, JSON.stringify(data).slice(0, 80) + '...');
    });
  } catch (err) {
    console.error('Parallel Error:', err.message);
  }
}

async function fetchWithResponseHandling() {
  console.log('\n--- Response Handling ---');
  const agent = new HttpsProxyAgent(HTTP_PROXY);
  try {
    const res = await fetch(IP_CHECK_URL, { agent });
    console.log('Status:', res.status, res.statusText);
    console.log('Headers:', Object.fromEntries(res.headers.entries()));
    const data = await res.json();
    console.log('Body:', data);
  } catch (err) {
    console.error('Error:', err.message);
  }
}

async function main() {
  console.log('=== node-fetch Proxy Examples - ProxyTurk ===\n');

  await fetchWithHttpProxy();
  await fetchWithSocks5Proxy();
  await parallelRequestsThroughProxy();
  await fetchWithResponseHandling();

  console.log('\n=== Done ===');
}

main().catch((err) => {
  console.error('Fatal error:', err);
  process.exit(1);
});
