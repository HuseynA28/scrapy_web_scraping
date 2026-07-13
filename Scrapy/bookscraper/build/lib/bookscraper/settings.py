# Scrapy settings for bookscraper project
#
# For simplicity, this file contains only settings considered important or
# commonly used. You can find more settings consulting the documentation:
#
#     https://docs.scrapy.org/en/latest/topics/settings.html
#     https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#     https://docs.scrapy.org/en/latest/topics/spider-middleware.html
import os 
BOT_NAME = "bookscraper"

SPIDER_MODULES = ["bookscraper.spiders"]
NEWSPIDER_MODULE = "bookscraper.spiders"

FEEDS = {
    "books.csv": {"format": "csv"}
}

ADDONS = {}


# USER_AGENT='Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:152.0) Gecko/20100101 Firefox/152.0'

# Crawl responsibly by identifying yourself (and your website) on the user-agent
#USER_AGENT = "bookscraper (+http://www.yourdomain.com)"

# Obey robots.txt rules
ROBOTSTXT_OBEY = False

# Concurrency and throttling settings
#CONCURRENT_REQUESTS = 16
CONCURRENT_REQUESTS_PER_DOMAIN = 1
DOWNLOAD_DELAY = 1

# Disable cookies (enabled by default)
#COOKIES_ENABLED = False

# Disable Telnet Console (enabled by default)
#TELNETCONSOLE_ENABLED = False

# Override the default request headers:
#DEFAULT_REQUEST_HEADERS = {
#    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
#    "Accept-Language": "en",
#}

# Enable or disable spider middlewares
# See https://docs.scrapy.org/en/latest/topics/spider-middleware.html
#SPIDER_MIDDLEWARES = {
#    "bookscraper.middlewares.BookscraperSpiderMiddleware": 543,
#}

# Enable or disable downloader middlewares
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html
#DOWNLOADER_MIDDLEWARES = {
#    "bookscraper.middlewares.BookscraperDownloaderMiddleware": 543,
#}

# Enable or disable extensions
# See https://docs.scrapy.org/en/latest/topics/extensions.html
#EXTENSIONS = {
#    "scrapy.extensions.telnet.TelnetConsole": None,
#}

# Configure item pipelines
# See https://docs.scrapy.org/en/latest/topics/item-pipeline.html


ITEM_PIPELINES = {
    "bookscraper.pipelines.BookscraperPipeline": 300,
    "bookscraper.pipelines.SavetoDuckDBPipeline": 400,
}

# Enable and configure the AutoThrottle extension (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/autothrottle.html
#AUTOTHROTTLE_ENABLED = True
# The initial download delay
#AUTOTHROTTLE_START_DELAY = 5
# The maximum download delay to be set in case of high latencies
#AUTOTHROTTLE_MAX_DELAY = 60
# The average number of requests Scrapy should be sending in parallel to
# each remote server
#AUTOTHROTTLE_TARGET_CONCURRENCY = 1.0
# Enable showing throttling stats for every response received:
#AUTOTHROTTLE_DEBUG = False

# Enable and configure HTTP caching (disabled by default)
# See https://docs.scrapy.org/en/latest/topics/downloader-middleware.html#httpcache-middleware-settings
#HTTPCACHE_ENABLED = True
#HTTPCACHE_EXPIRATION_SECS = 0
#HTTPCACHE_DIR = "httpcache"
#HTTPCACHE_IGNORE_HTTP_CODES = []
#HTTPCACHE_STORAGE = "scrapy.extensions.httpcache.FilesystemCacheStorage"

# Set settings whose default value is deprecated to a future-proof value
FEED_EXPORT_ENCODING = "utf-8"



##ADD YOUR KEY HERE
# SCRAPEOPS_API_KEY = os.environ.get('SCRAPEOPS_API_KEY')
# SCRAPEOPS_FAKE_USER_AGENT_ENABLED = False
# SCRAPEOPS_FAKE_BROWSER_HEADER_ENABLED = False
# SCRAPEOPS_NUM_RESULTS = 100

# DOWNLOADER_MIDDLEWARES = {
#     'bookscraper.middlewares.ScrapeOpsFakeBrowserHeaderMiddleware': 300,
#     'bookscraper.middlewares.ScrapeOpsFakeUserAgentMiddleware': 400,
#     # 'rotating_proxies.middlewares.RotatingProxyMiddleware': 610,
#     # 'rotating_proxies.middlewares.BanDetectionMiddleware': 620,
# }




# ROTATING_PROXY_LIST_PATH = 'proxies.txt'

# ROTATING_PROXY_CLOSE_SPIDER = False

# # give up on a proxy after 8 seconds instead of 180
# DOWNLOAD_TIMEOUT = 8

# # try many proxies per page before giving up (since most are dead)
# ROTATING_PROXY_PAGE_RETRY_TIMES = 30

# # don't stop the spider if lots of proxies die
# ROTATING_PROXY_CLOSE_SPIDER = False

# # check more proxies at once instead of one-at-a-time
# CONCURRENT_REQUESTS = 50
# CONCURRENT_REQUESTS_PER_DOMAIN = 50


import os
from dotenv import load_dotenv

# .env sitting right next to settings.py (inner bookscraper folder)
env_path = os.path.join(os.path.dirname(__file__), '.env')
load_dotenv(dotenv_path=env_path)



# Decodo proxy settings
# DECODO_PROXY_ENABLED = False
# DECODO_USERNAME = os.environ.get('DECODO_USERNAME')
# DECODO_PASSWORD = os.environ.get('DECODO_PASSWORD')
# DECODO_ENDPOINT = 'http://dc.decodo.com:10004'  

# # DECODO_USERNAME="sp15i8hja5"
# # DECODO_PASSWORD='umIaWczft0_xK819iK'
# DOWNLOADER_MIDDLEWARES = {
#     'bookscraper.middlewares.ScrapeOpsFakeUserAgentMiddleware': 410,
#     'bookscraper.middlewares.ScrapeOpsFakeBrowserHeaderMiddleware': 400,
#     'bookscraper.middlewares.DecodoProxyMiddleware': 600,
  
# }

# SCRAPEOPS_API_KEY = os.environ.get('SCRAPEOPS_API_KEY')
# SCRAPEOPS_PROXY_ENABLED = True

# DOWNLOADER_MIDDLEWARES = {
#     'scrapeops_scrapy_proxy_sdk.scrapeops_scrapy_proxy_sdk.ScrapeOpsScrapyProxySdk': 725,
# }


DOWNLOADER_MIDDLEWARES = {
    'bookscraper.middlewares.FakeBrowserHeaderMiddlewareManual': 400,  
    'bookscraper.middlewares.FakeUserAgentMiddlewareManual': 401,  
    # 'rotating_proxies.middlewares.RotatingProxyMiddleware': 610,
}