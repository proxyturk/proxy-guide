// Get your proxy credentials at https://proxyturk.com

const puppeteer = require('puppeteer');

// Proxy credentials - replace with your ProxyTurk credentials
const PROXY_HOST = process.env.PROXY_HOST || 'proxy.proxyturk.com';
const PROXY_PORT = process.env.PROXY_PORT || '8080';
const PROXY_USER = process.env.PROXY_USER || 'your_username';
const PROXY_PASS = process.env.PROXY_PASS || 'your_password';

const PROXY_SERVER = `${PROXY_HOST}:${PROXY_PORT}`;

async function main() {
  console.log('=== Puppeteer Proxy Example - ProxyTurk ===\n');

  const browser = await puppeteer.launch({
    headless: true,
    args: [
      `--proxy-server=${PROXY_SERVER}`,
    ],
  });

  try {
    const page = await browser.newPage();

    // Authenticated proxy: Puppeteer doesn't support proxy auth natively,
    // so we use page.authenticate() for HTTP basic auth
    await page.authenticate({
      username: PROXY_USER,
      password: PROXY_PASS,
    });

    console.log('Navigating to httpbin.org/ip through proxy...');
    await page.goto('https://httpbin.org/ip', {
      waitUntil: 'networkidle2',
      timeout: 30000,
    });

    const content = await page.content();
    const bodyText = await page.evaluate(() => document.body.innerText);
    console.log('Page content (IP):', bodyText.trim());

    console.log('\nTaking screenshot...');
    await page.screenshot({ path: 'puppeteer-proxy-screenshot.png' });
    console.log('Screenshot saved: puppeteer-proxy-screenshot.png');

    console.log('\nExtracting page content...');
    const title = await page.title();
    console.log('Page title:', title);
  } catch (err) {
    console.error('Error:', err.message);
    throw err;
  } finally {
    await browser.close();
    console.log('\nBrowser closed.');
  }

  console.log('\n=== Done ===');
}

main().catch((err) => {
  console.error('Fatal error:', err);
  process.exit(1);
});
