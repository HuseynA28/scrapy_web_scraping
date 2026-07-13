# Define here the models for your spider middleware
#
# See documentation in:
# https://docs.scrapy.org/en/latest/topics/spider-middleware.html

from scrapy import signals

# useful for handling different item types with a single interface
from itemadapter import ItemAdapter


class BookscraperSpiderMiddleware:
    # Not all methods need to be defined. If a method is not defined,
    # scrapy acts as if the spider middleware does not modify the
    # passed objects.

    @classmethod
    def from_crawler(cls, crawler):
        # This method is used by Scrapy to create your spiders.
        s = cls()
        crawler.signals.connect(s.spider_opened, signal=signals.spider_opened)
        return s

    def process_spider_input(self, response, spider):
        # Called for each response that goes through the spider
        # middleware and into the spider.

        # Should return None or raise an exception.
        return None

    def process_spider_output(self, response, result, spider):
        # Called with the results returned from the Spider, after
        # it has processed the response.

        # Must return an iterable of Request, or item objects.
        for i in result:
            yield i

    def process_spider_exception(self, response, exception, spider):
        # Called when a spider or process_spider_input() method
        # (from other spider middleware) raises an exception.

        # Should return either None or an iterable of Request or item objects.
        pass

    async def process_start(self, start):
        # Called with an async iterator over the spider start() method or the
        # matching method of an earlier spider middleware.
        async for item_or_request in start:
            yield item_or_request

    def spider_opened(self, spider):
        spider.logger.info("Spider opened: %s" % spider.name)


class BookscraperDownloaderMiddleware:
    # Not all methods need to be defined. If a method is not defined,
    # scrapy acts as if the downloader middleware does not modify the
    # passed objects.

    @classmethod
    def from_crawler(cls, crawler):
        # This method is used by Scrapy to create your spiders.
        s = cls()
        crawler.signals.connect(s.spider_opened, signal=signals.spider_opened)
        return s

    def process_request(self, request, spider):
        # Called for each request that goes through the downloader
        # middleware.

        # Must either:
        # - return None: continue processing this request
        # - or return a Response object
        # - or return a Request object
        # - or raise IgnoreRequest: process_exception() methods of
        #   installed downloader middleware will be called
        return None

    def process_response(self, request, response, spider):
        # Called with the response returned from the downloader.

        # Must either;
        # - return a Response object
        # - return a Request object
        # - or raise IgnoreRequest
        return response

    def process_exception(self, request, exception, spider):
        # Called when a download handler or a process_request()
        # (from other downloader middleware) raises an exception.

        # Must either:
        # - return None: continue processing this exception
        # - return a Response object: stops process_exception() chain
        # - return a Request object: stops process_exception() chain
        pass

    def spider_opened(self, spider):
        spider.logger.info("Spider opened: %s" % spider.name)


from urllib.parse import urlencode
from random import randint
import requests

DEFAULT_USER_AGENT = (
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
    'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
)


class ScrapeOpsFakeUserAgentMiddleware:

    @classmethod
    def from_crawler(cls, crawler):
        return cls(crawler.settings)

    def __init__(self, settings):
        self.scrapeops_api_key = settings.get('SCRAPEOPS_API_KEY')
        self.scrapeops_endpoint = settings.get(
            'SCRAPEOPS_FAKE_USER_AGENT_ENDPOINT',
            'https://headers.scrapeops.io/v1/user-agents'
        )
        self.scrapeops_fake_user_agents_active = settings.get(
            'SCRAPEOPS_FAKE_USER_AGENT_ENABLED', True
        )
        self.scrapeops_num_results = settings.get('SCRAPEOPS_NUM_RESULTS', 100)
        self.user_agents_list = []
        self._get_user_agents_list()
        self._scrapeops_fake_user_agents_enabled()

    def _get_user_agents_list(self):
        payload = {'api_key': self.scrapeops_api_key}
        if self.scrapeops_num_results is not None:
            payload['num_results'] = self.scrapeops_num_results
        try:
            response = requests.get(
                self.scrapeops_endpoint,
                params=urlencode(payload),
                timeout=10,
            )
            json_response = response.json()
            self.user_agents_list = json_response.get('result', [])
        except Exception:
            self.user_agents_list = []

    def _get_random_user_agent(self):
        # Fallback if the list is empty (bad key, quota hit, or network error)
        if not self.user_agents_list:
            return DEFAULT_USER_AGENT
        random_index = randint(0, len(self.user_agents_list) - 1)
        return self.user_agents_list[random_index]

    def _scrapeops_fake_user_agents_enabled(self):
        if (self.scrapeops_api_key is None
                or self.scrapeops_api_key == ''
                or self.scrapeops_fake_user_agents_active is False):
            self.scrapeops_fake_user_agents_active = False
        else:
            self.scrapeops_fake_user_agents_active = True

    def process_request(self, request, spider):
            if self.scrapeops_fake_user_agents_active:
                ua = self._get_random_user_agent()
                request.headers['User-Agent'] = ua
                print(">>> Using User-Agent:", ua)
                # spider.logger.info(f"Using User-Agent: {ua}")



class ScrapeOpsFakeBrowserHeaderMiddleware:

    @classmethod
    def from_crawler(cls, crawler):
        return cls(crawler.settings)

    def __init__(self, settings):
        self.scrapeops_api_key = settings.get('SCRAPEOPS_API_KEY')
        self.scrapeops_endpoint = settings.get(
            'SCRAPEOPS_FAKE_BROWSER_HEADER_ENDPOINT',
            'https://headers.scrapeops.io/v1/browser-headers'
        )
        self.scrapeops_fake_browser_headers_active = settings.get(
            'SCRAPEOPS_FAKE_BROWSER_HEADER_ENABLED', True
        )
        self.scrapeops_num_results = settings.get('SCRAPEOPS_NUM_RESULTS', 100)
        self.headers_list = []
        self._get_headers_list()
        self._scrapeops_fake_browser_headers_enabled()

    def _get_headers_list(self):
        payload = {'api_key': self.scrapeops_api_key}
        if self.scrapeops_num_results is not None:
            payload['num_results'] = self.scrapeops_num_results
        try:
            response = requests.get(
                self.scrapeops_endpoint,
                params=urlencode(payload),
                timeout=10,
            )
            json_response = response.json()
            self.headers_list = json_response.get('result', [])
        except Exception:
            self.headers_list = []

    def _get_random_browser_header(self):
        if not self.headers_list:
            return {}
        random_index = randint(0, len(self.headers_list) - 1)
        return self.headers_list[random_index]

    def _scrapeops_fake_browser_headers_enabled(self):
        if (self.scrapeops_api_key is None
                or self.scrapeops_api_key == ''
                or self.scrapeops_fake_browser_headers_active is False):
            self.scrapeops_fake_browser_headers_active = False
        else:
            self.scrapeops_fake_browser_headers_active = True

    def process_request(self, request, spider):
            if self.scrapeops_fake_browser_headers_active:
                random_header = self._get_random_browser_header()
                print(">>> Applying browser header:", random_header)
                for key, value in random_header.items():
                    request.headers[key] = value




import base64


class DecodoProxyMiddleware:

    @classmethod
    def from_crawler(cls, crawler):
        return cls(crawler.settings)

    def __init__(self, settings):
        self.proxy_active = settings.getbool('DECODO_PROXY_ENABLED', False)
        self.username = settings.get('DECODO_USERNAME')
        self.password = settings.get('DECODO_PASSWORD')
        self.endpoint = settings.get('DECODO_ENDPOINT', 'http://dc.decodo.com:10001')

    def process_request(self, request, spider):
        if not self.proxy_active:
            return
        request.meta['proxy'] = self.endpoint
        creds = f"{self.username}:{self.password}"
        encoded = base64.b64encode(creds.encode()).decode()
        request.headers['Proxy-Authorization'] = f"Basic {encoded}"
        print(">>> Using Decodo proxy:", self.endpoint, "for", request.url)




import os
import json
from random import choice

DEFAULT_USER_AGENT = (
    'Mozilla/5.0 (Windows NT 10.0; Win64; x64) '
    'AppleWebKit/537.36 (KHTML, like Gecko) Chrome/145.0.0.0 Safari/537.36'
)

# folder where this middlewares.py lives, so the data files are found reliably
BASE_DIR = os.path.dirname(__file__)


class FakeUserAgentMiddlewareManual:

    @classmethod
    def from_crawler(cls, crawler):
        return cls(crawler.settings)

    def __init__(self, settings):
        self.active = settings.getbool('FAKE_USER_AGENT_ENABLED', True)
        path = settings.get('USER_AGENTS_FILE', os.path.join(BASE_DIR, 'user_agents.txt'))
        self.user_agents_list = self._load_user_agents(path)

    def _load_user_agents(self, path):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                # one user-agent per line, skip blanks
                return [line.strip() for line in f if line.strip()]
        except Exception:
            return []

    def _get_random_user_agent(self):
        if not self.user_agents_list:
            return DEFAULT_USER_AGENT
        return choice(self.user_agents_list)

    def process_request(self, request, spider):
        if self.active:
            ua = self._get_random_user_agent()
            request.headers['User-Agent'] = ua
            print(">>> Using User-Agent:", ua)


class FakeBrowserHeaderMiddlewareManual:

    @classmethod
    def from_crawler(cls, crawler):
        return cls(crawler.settings)

    def __init__(self, settings):
        self.active = settings.getbool('FAKE_BROWSER_HEADER_ENABLED', True)
        path = settings.get('BROWSER_HEADERS_FILE', os.path.join(BASE_DIR, 'browser_headers.json'))
        self.headers_list = self._load_headers(path)

    def _load_headers(self, path):
        try:
            with open(path, 'r', encoding='utf-8') as f:
                return json.load(f)   # a list of header dicts
        except Exception:
            return []

    def _get_random_browser_header(self):
        if not self.headers_list:
            return {}
        return choice(self.headers_list)

    def process_request(self, request, spider):
        if self.active:
            header = self._get_random_browser_header()
            print(">>> Applying browser header:", header)
            for key, value in header.items():
                request.headers[key] = value