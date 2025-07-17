import scrapy
from quotes_spider.spiders.logutils import get_logger

logger = get_logger("scrapy_quotes")

class QuotesSpider(scrapy.Spider):
    name = "quotes"

    def start_requests(self):
        url = "http://quotes.toscrape.com"
        logger.info(f"Starting scrape: {url}")
        yield scrapy.Request(url=url, callback=self.parse)

    def parse(self, response):
        logger.info(f"Received response: {response.url}")
        for quote in response.css("div.quote"):
            text = quote.css("span.text::text").get()
            author = quote.css("small.author::text").get()
            logger.info(f"Scraped quote: {text} — {author}")
            yield {"text": text, "author": author}

        next_page = response.css("li.next a::attr(href)").get()
        if next_page:
            next_url = response.urljoin(next_page)
            logger.info(f"Following pagination: {next_url}")
            yield scrapy.Request(url=next_url, callback=self.parse)
        else:
            logger.info("No more pages")