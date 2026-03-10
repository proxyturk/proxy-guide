# Get your proxy credentials at https://proxyturk.com
"""
Scrapy spider with proxy middleware.

Custom ProxyMiddleware class that rotates proxies for each request.
Spider scrapes httpbin.org/ip to verify the proxy IP.

How to run:
    pip install scrapy
    export PROXY_HOST="proxy.proxyturk.com"
    export PROXY_PORT="8080"
    export PROXY_USER="your_username"
    export PROXY_PASS="your_password"
    scrapy runspider scrapy_proxy.py
"""

import os
import scrapy
from scrapy import Spider
from scrapy.http import Request, Response

PROXY_HOST = os.getenv("PROXY_HOST", "proxy.proxyturk.com")
PROXY_PORT = os.getenv("PROXY_PORT", "8080")
PROXY_USER = os.getenv("PROXY_USER", "")
PROXY_PASS = os.getenv("PROXY_PASS", "")


class ProxyMiddleware:
    """
    Scrapy middleware that assigns a proxy to each request.
    Supports proxy rotation from a list.
    """

    def __init__(self, proxies: list[str]) -> None:
        self.proxies = proxies
        self._index = 0

    @classmethod
    def from_crawler(cls, crawler) -> "ProxyMiddleware":
        proxies = crawler.settings.getlist("PROXY_LIST", [])
        if not proxies:
            # Build from env
            if PROXY_USER and PROXY_PASS:
                url = f"http://{PROXY_USER}:{PROXY_PASS}@{PROXY_HOST}:{PROXY_PORT}"
            else:
                url = f"http://{PROXY_HOST}:{PROXY_PORT}"
            proxies = [url]
        return cls(proxies)

    def process_request(self, request: Request, spider: Spider) -> None:
        if self.proxies:
            proxy = self.proxies[self._index % len(self.proxies)]
            self._index += 1
            request.meta["proxy"] = proxy


class IpCheckSpider(Spider):
    """Spider that fetches httpbin.org/ip to verify proxy."""

    name = "ip_check"
    allowed_domains = ["httpbin.org"]
    start_urls = ["https://httpbin.org/ip"]

    custom_settings = {
        "DOWNLOADER_MIDDLEWARES": {
            "__main__.ProxyMiddleware": 350,
        },
        "PROXY_LIST": [],
    }

    def parse(self, response: Response) -> None:
        yield {"url": response.url, "body": response.text}


# Scrapy runspider entry point
if __name__ == "__main__":
    from scrapy.crawler import CrawlerProcess

    # Build proxy URL
    if PROXY_USER and PROXY_PASS:
        proxy_url = f"http://{PROXY_USER}:{PROXY_PASS}@{PROXY_HOST}:{PROXY_PORT}"
    else:
        proxy_url = f"http://{PROXY_HOST}:{PROXY_PORT}"

    process = CrawlerProcess(
        settings={
            "DOWNLOADER_MIDDLEWARES": {
                "__main__.ProxyMiddleware": 350,
            },
            "PROXY_LIST": [proxy_url],
        }
    )
    process.crawl(IpCheckSpider)
    process.start()
