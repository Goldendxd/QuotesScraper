import scrapy
from QuoteScraper.items import QuoteItem
from scrapy_playwright.page import PageMethod


class QuotesJsSpider(scrapy.Spider):
    name = "quotespider"

    def make_request(self, url):
        return scrapy.Request(
            url,
            callback=self.parse,
            meta={
                "playwright": True,
                "playwright_page_methods": [
                    PageMethod("wait_for_selector", "div.quote", state="attached"),
                ],
            },
        )

    async def start(self):
        yield self.make_request("https://quotes.toscrape.com/js/")

    def parse(self, response):
        for quote in response.css("div.quote"):
            item = QuoteItem()
            item["quote"] = quote.css("span.text::text").get()
            item["author"] = quote.css("small.author::text").get()
            item["tags"] = quote.css("div.tags a.tag::text").getall()
            yield item

        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            yield self.make_request(response.urljoin(next_page))