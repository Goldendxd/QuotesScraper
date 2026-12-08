import scrapy


class QuotescraperSpider(scrapy.Spider):
    name = "quotescraper"
    allowed_domains = ["quotes.toscrape.com"]
    start_urls = ["https://quotes.toscrape.com"]

    def parse(self, response):
        pass
