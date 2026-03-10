// Get your proxy credentials at https://proxyturk.com

const { chromium, firefox, webkit } = require('playwright');

// Proxy credentials - replace with your ProxyTurk credentials
const PROXY_HOST = process.env.PROXY_HOST || 'proxy.proxyturk.com';
const PROXY_PORT = process.env.PROXY_PORT || '8080';
const PROXY_USER = process.env.PROXY_USER || 'your_username';
const PROXY_PASS = process.env.PROXY_PASS || 'your_password';

const proxyConfig = {
  server: `http://${PROXY_HOST}:${PROXY_PORT}`,
  username: PROXY_USER,
  password: PROXY_PASS,
};

async function runWithChromium() {
  console.log('\n--- Playwright Chromium with Proxy ---');
  const browser = await chromium.launch({ headless: true });
  try {
    const context = await browser.newContext({ proxy: proxyConfig });
    const page = await context.newPage();
    await page.goto('https://httpbin.org/ip', { waitUntil: 'networkidle' });
    const text = await page.locator('body').innerText();
    console.log('Chromium - Proxy IP:', text.trim());
    await page.screenshot({ path: 'playwright-chromium-screenshot.png' });
    console.log('Screenshot saved: playwright-chromium-screenshot.png');
    await context.close();
  } finally {
    await browser.close();
  }
}

async function runWithFirefox() {
  console.log('\n--- Playwright Firefox with Proxy ---');
  const browser = await firefox.launch({ headless: true });
  try {
    const context = await browser.newContext({ proxy: proxyConfig });
    const page = await context.newPage();
    await page.goto('https://httpbin.org/ip', { waitUntil: 'networkidle' });
    const text = await page.locator('body').innerText();
    console.log('Firefox - Proxy IP:', text.trim());
    await context.close();
  } finally {
    await browser.close();
  }
}

async function runWithWebkit() {
  console.log('\n--- Playwright WebKit with Proxy ---');
  const browser = await webkit.launch({ headless: true });
  try {
    const context = await browser.newContext({ proxy: proxyConfig });
    const page = await context.newPage();
    await page.goto('https://httpbin.org/ip', { waitUntil: 'networkidle' });
    const text = await page.locator('body').innerText();
    console.log('WebKit - Proxy IP:', text.trim());
    await context.close();
  } finally {
    await browser.close();
  }
}

async function main() {
  console.log('=== Playwright Proxy Examples - ProxyTurk ===\n');

  await runWithChromium();

  // Uncomment to test Firefox and WebKit:
  // await runWithFirefox();
  // await runWithWebkit();

  console.log('\n=== Done ===');
}

main().catch((err) => {
  console.error('Fatal error:', err);
  process.exit(1);
});
