# ScrapydWeb settings

############################## ScrapydWeb #####################################
SCRAPYDWEB_BIND = '0.0.0.0'
SCRAPYDWEB_PORT = 5000

# Basic auth for the dashboard (change these!)
ENABLE_AUTH = True
USERNAME = 'admin'
PASSWORD = 'changeme'

############################## Scrapyd ########################################
# 'scrapyd' is the docker-compose service name; Docker's internal DNS resolves it
SCRAPYD_SERVERS = [
    'scrapyd:6800',
]

# LogParser runs inside the scrapyd container and writes stats
ENABLE_LOGPARSER = False   # logparser runs in the scrapyd container instead
LOCAL_SCRAPYD_LOGS_DIR = ''

############################## Page Display ###################################
SHOW_SCRAPYD_ITEMS = True

############################## Monitor & Alert ################################
ENABLE_MONITOR = False
