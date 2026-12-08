BOT_NAME = "QuoteScraper"

SPIDER_MODULES = ["QuoteScraper.spiders"]
NEWSPIDER_MODULE = "QuoteScraper.spiders"

ADDONS = {}

ROBOTSTXT_OBEY = False

# Playwright (a request still has to opt in with meta={"playwright": True})
DOWNLOAD_HANDLERS = {
    "http": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
    "https": "scrapy_playwright.handler.ScrapyPlaywrightDownloadHandler",
}
TWISTED_REACTOR = "twisted.internet.asyncioreactor.AsyncioSelectorReactor"
PLAYWRIGHT_BROWSER_TYPE = "chromium"
PLAYWRIGHT_LAUNCH_OPTIONS = {"headless": True}

CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1

DOWNLOADER_MIDDLEWARE_RESPONSE_EXCEPTIONS = True
FEED_EXPORT_ENCODING = "utf-8"
FEED_MODE = "create"