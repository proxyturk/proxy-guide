// Get your proxy credentials at https://proxyturk.com

const axios = require('axios');
const { HttpsProxyAgent } = require('https-proxy-agent');
const { SocksProxyAgent } = require('socks-proxy-agent');

// Proxy credentials - replace with your ProxyTurk credentials
const PROXY_HOST = process.env.PROXY_HOST || 'proxy.proxyturk.com';
const PROXY_PORT = process.env.PROXY_PORT || '8080';
const PROXY_USER = process.env.PROXY_USER || 'your_username';
const PROXY_PASS = process.env.PROXY_PASS || 'your_password';

// Proxy URLs
const HTTP_PROXY = `http://${PROXY_USER}:${PROXY_PASS}@${PROXY_HOST}:${PROXY_PORT}`;
const SOCKS5_PROXY = `socks5://${PROXY_USER}:${PROXY_PASS}@${PROXY_HOST}:${PROXY_PORT}`;

const IP_CHECK_URL = 'https://httpbin.org/ip';

async function verifyIP(label) {
  try {
    const { data } = await axios.get(IP_CHECK_URL);
    console.log(`[${label}] Your IP: ${data.origin}`);
    return data.origin;
  } catch (err) {
    console.error(`[${label}] Error:`, err.message);
    throw err;
  }
}

async function axiosHttpProxy() {
  console.log('\n--- HTTP Proxy with Axios ---');
  try {
    const response = await axios.get(IP_CHECK_URL, {
      proxy: {
        host: PROXY_HOST,
        port: parseInt(PROXY_PORT, 10),
        auth: {
          username: PROXY_USER,
          password: PROXY_PASS,
        },
      },
    });
    console.log('HTTP Proxy IP:', response.data.origin);
  } catch (err) {
    console.error('HTTP Proxy Error:', err.message);
  }
}

async function axiosHttpsProxy() {
  console.log('\n--- HTTPS Proxy with https-proxy-agent ---');
  const agent = new HttpsProxyAgent(HTTP_PROXY);
  try {
    const response = await axios.get(IP_CHECK_URL, {
      httpsAgent: agent,
      httpAgent: agent,
    });
    console.log('HTTPS Proxy IP:', response.data.origin);
  } catch (err) {
    console.error('HTTPS Proxy Error:', err.message);
  }
}

async function axiosSocks5Proxy() {
  console.log('\n--- SOCKS5 Proxy with socks-proxy-agent ---');
  const agent = new SocksProxyAgent(SOCKS5_PROXY);
  try {
    const response = await axios.get(IP_CHECK_URL, {
      httpsAgent: agent,
      httpAgent: agent,
    });
    console.log('SOCKS5 Proxy IP:', response.data.origin);
  } catch (err) {
    console.error('SOCKS5 Proxy Error:', err.message);
  }
}

async function axiosWithCustomHeaders() {
  console.log('\n--- Request with Custom Headers + Proxy ---');
  const agent = new HttpsProxyAgent(HTTP_PROXY);
  try {
    const response = await axios.get(IP_CHECK_URL, {
      httpsAgent: agent,
      httpAgent: agent,
      headers: {
        'User-Agent': 'ProxyTurk-NodeJS-Example/1.0',
        'Accept': 'application/json',
        'X-Custom-Header': 'proxy-demo',
      },
    });
    console.log('Response:', response.data);
  } catch (err) {
    console.error('Custom Headers Error:', err.message);
  }
}

async function main() {
  console.log('=== Axios Proxy Examples - ProxyTurk ===\n');

  // Direct request (no proxy) - verify current IP
  await verifyIP('Direct');

  await axiosHttpProxy();
  await axiosHttpsProxy();
  await axiosSocks5Proxy();
  await axiosWithCustomHeaders();

  console.log('\n=== Done ===');
}

main().catch((err) => {
  console.error('Fatal error:', err);
  process.exit(1);
});
