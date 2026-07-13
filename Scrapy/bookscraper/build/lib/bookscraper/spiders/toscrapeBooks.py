import scrapy
from ..items import BookscraperItem
import random
# class ToscrapebooksSpider(scrapy.Spider):
#     name = "toscrapeBooks"
#     allowed_domains = ["books.toscrape.com"]
#     start_urls = ["https://books.toscrape.com"]

#     def parse(self, response):
#         books=response.css('article.product_pod')
#         for book in books:
#             yield {
#                  'name': book.css('h3 a::attr(title)').get(),
#                  'price': book.css('.product_price .price_color::text').get(),
#                   'url': book.css('h3 a').attrib['href'] }
        
#         next_page= response.css("li.next a::attr(href)").get()
#         if next_page is not None:
#             next_page_url=response.urljoin(next_page)
#             yield response.follow(next_page_url, callback=self.parse)








# class ToscrapebooksSpider(scrapy.Spider):
#     name = "toscrapeBooks"
#     allowed_domains = ["books.toscrape.com"]
#     start_urls = ["https://books.toscrape.com"]
#     # user_agent_list = [
#     #     "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:152.0) Gecko/20100101 Firefox/152.0",
#     #     "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
#     #     "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36 Edg/126.0.0.0",
#     #     "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Safari/605.1.15",
#     #     "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
#     #     "Mozilla/5.0 (X11; Linux x86_64; rv:127.0) Gecko/20100101 Firefox/127.0",
#     #     "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36",
#     #     "Mozilla/5.0 (iPhone; CPU iPhone OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1",
#     #     "Mozilla/5.0 (iPad; CPU OS 17_5 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.5 Mobile/15E148 Safari/604.1",
#     #     "Mozilla/5.0 (Linux; Android 14; Pixel 8) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36",
#     #     "Mozilla/5.0 (Linux; Android 14; SM-S928B) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/126.0.0.0 Mobile Safari/537.36",
#     # ]
#     def parse(self, response):
#         books = response.css('article.product_pod')

#         for book in books:
#             relative_url = book.css('h3 a::attr(href)').get()
#             book_url = response.urljoin(relative_url)
#             yield response.follow(book_url, callback=self.parse_book_page, #headers={'User-Agent': random.choice(self.user_agent_list)} 
#                                   )

#         next_page = response.css("li.next a::attr(href)").get()
#         if next_page is not None:
#             next_page_url = response.urljoin(next_page)
#             yield response.follow(next_page_url, callback=self.parse,  #headers={'User-Agent': random.choice(self.user_agent_list)}
#                                   )

#     def parse_book_page(self, response):
#         table_rows = response.css("table tr")
#         book_item=BookscraperItem()

#         book_item['url'] = response.url
#         book_item['title'] = response.css('.product_main h1::text').get()
#         book_item['upc'] = table_rows[0].css("td ::text").get()
#         book_item['product_type'] = table_rows[1].css("td ::text").get()
#         book_item['price_excl_tax'] = table_rows[2].css("td ::text").get()
#         book_item['price_incl_tax'] = table_rows[3].css("td ::text").get()
#         book_item['tax'] = table_rows[4].css("td ::text").get()
#         book_item['availability'] = table_rows[5].css("td ::text").get()
#         book_item['num_reviews'] = table_rows[6].css("td ::text").get()
#         book_item['stars'] = response.css("p.star-rating").attrib['class'].split()[-1]
#         book_item['category'] = response.xpath(
#             "//ul[@class='breadcrumb']/li[not(@class='active')][last()]/a/text()"
#         ).get()
#         book_item['description'] = response.xpath(
#             "//div[@id='product_description']/following-sibling::p/text()"
#         ).get()
#         book_item['price'] = response.css('.product_main .price_color::text').get()

#         yield book_item






import os
from urllib.parse import urlencode
from dotenv import load_dotenv

# env_path = os.path.join(os.path.dirname(__file__), '.env')
# load_dotenv(dotenv_path=env_path)

# SCRAPEOPS_API_KEY = os.environ.get('SCRAPEOPS_API_KEY')

# def get_proxy_url(url):
#     payload = {
#         'api_key': SCRAPEOPS_API_KEY, 
#         'url': url,
#         'mobile': 'true',
#         'country': 'cn', 
#         'residential': 'true'}
#     return 'https://proxy.scrapeops.io/v1/?' + urlencode(payload)


class ToscrapebooksSpider(scrapy.Spider):
    name = "toscrapeBooks"
    allowed_domains = ["books.toscrape.com", "proxy.scrapeops.io"]
    start_urls = ["https://books.toscrape.com"]

    # def start_requests(self):
    #     yield scrapy.Request(url=get_proxy_url(self.start_urls[0]), callback=self.parse)

    def parse(self, response):
        books = response.css('article.product_pod')

        for book in books:
            relative_url = book.css('h3 a::attr(href)').get()
            book_url = response.urljoin(relative_url)
            yield scrapy.Request(
                # url=get_proxy_url(book_url),
                url=book_url,
                callback=self.parse_book_page,
                meta={'real_url': book_url}
            )

        next_page = response.css("li.next a::attr(href)").get()
        if next_page is not None:
            next_page_url = response.urljoin(next_page)
            yield scrapy.Request(
                url=next_page_url,
                # url=get_proxy_url(next_page_url),
                callback=self.parse
            )

    def parse_book_page(self, response):
        table_rows = response.css("table tr")
        book_item = BookscraperItem()

        book_item['url'] = response.meta['real_url']   # clean URL, not proxied
        book_item['title'] = response.css('.product_main h1::text').get()
        book_item['upc'] = table_rows[0].css("td ::text").get()
        book_item['product_type'] = table_rows[1].css("td ::text").get()
        book_item['price_excl_tax'] = table_rows[2].css("td ::text").get()
        book_item['price_incl_tax'] = table_rows[3].css("td ::text").get()
        book_item['tax'] = table_rows[4].css("td ::text").get()
        book_item['availability'] = table_rows[5].css("td ::text").get()
        book_item['num_reviews'] = table_rows[6].css("td ::text").get()
        book_item['stars'] = response.css("p.star-rating").attrib['class'].split()[-1]
        book_item['category'] = response.xpath(
            "//ul[@class='breadcrumb']/li[not(@class='active')][last()]/a/text()"
        ).get()
        book_item['description'] = response.xpath(
            "//div[@id='product_description']/following-sibling::p/text()"
        ).get()
        book_item['price'] = response.css('.product_main .price_color::text').get()

        yield book_item