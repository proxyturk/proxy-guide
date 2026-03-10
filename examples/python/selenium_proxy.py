# Get your proxy credentials at https://proxyturk.com
"""
Selenium WebDriver with proxy configuration.

Uses Chrome WebDriver with proxy support. For authenticated proxies, creates
a Chrome extension to inject credentials. Navigates to httpbin.org/ip to
verify the proxy IP and takes a screenshot.

How to run:
    pip install selenium
    # Chrome/ChromeDriver must be installed
    export PROXY_HOST="proxy.proxyturk.com"
    export PROXY_PORT="8080"
    export PROXY_USER="your_username"
    export PROXY_PASS="your_password"
    python selenium_proxy.py
"""

import os
import zipfile
import tempfile
from selenium import webdriver
from selenium.webdriver.chrome.options import Options

PROXY_HOST = os.getenv("PROXY_HOST", "proxy.proxyturk.com")
PROXY_PORT = os.getenv("PROXY_PORT", "8080")
PROXY_USER = os.getenv("PROXY_USER", "")
PROXY_PASS = os.getenv("PROXY_PASS", "")


def create_proxy_auth_extension(host: str, port: str, user: str, password: str) -> str:
    """Create a Chrome extension for proxy authentication."""
    manifest_json = """
    {
        "version": "1.0.0",
        "manifest_version": 2,
        "name": "Proxy Auth",
        "permissions": ["proxy", "tabs", "unlimitedStorage", "storage", "<all_urls>"],
        "background": {"scripts": ["background.js"]}
    }
    """

    background_js = f"""
    var config = {{
        mode: "fixed_servers",
        rules: {{
            singleProxy: {{
                scheme: "http",
                host: "{host}",
                port: parseInt({port})
            }},
            bypassList: ["localhost"]
        }}
    }};

    chrome.proxy.settings.set({{value: config, scope: "regular"}}, function() {{}});

    function callbackFn(details) {{
        return {{
            authCredentials: {{
                username: "{user}",
                password: "{password}"
            }}
        }};
    }}

    chrome.webRequest.onAuthRequired.addListener(
        callbackFn,
        {{urls: ["<all_urls>"]}},
        ['blocking']
    );
    """

    with tempfile.NamedTemporaryFile(suffix=".zip", delete=False) as zf:
        with zipfile.ZipFile(zf.name, "w", zipfile.ZIP_DEFLATED) as z:
            z.writestr("manifest.json", manifest_json)
            z.writestr("background.js", background_js)
        return zf.name


def main() -> None:
    chrome_options = Options()

    if PROXY_USER and PROXY_PASS:
        # Authenticated proxy: use extension
        ext_path = create_proxy_auth_extension(
            PROXY_HOST, PROXY_PORT, PROXY_USER, PROXY_PASS
        )
        chrome_options.add_extension(ext_path)
        chrome_options.add_argument(f"--proxy-server=http://{PROXY_HOST}:{PROXY_PORT}")
    else:
        # Unauthenticated proxy
        chrome_options.add_argument(f"--proxy-server=http://{PROXY_HOST}:{PROXY_PORT}")

    # Headless mode (set to False to see the browser)
    chrome_options.add_argument("--headless=new")
    chrome_options.add_argument("--no-sandbox")
    chrome_options.add_argument("--disable-dev-shm-usage")

    driver = None
    try:
        driver = webdriver.Chrome(options=chrome_options)
        driver.get("https://httpbin.org/ip")
        driver.implicitly_wait(10)

        body = driver.find_element("tag name", "body")
        print(f"Proxy IP response: {body.text}")

        screenshot_path = "proxy_screenshot.png"
        driver.save_screenshot(screenshot_path)
        print(f"Screenshot saved to {screenshot_path}")

    except Exception as e:
        print(f"Error: {e}")
        print("Ensure Chrome and ChromeDriver are installed and compatible.")
    finally:
        if driver:
            driver.quit()


if __name__ == "__main__":
    main()
