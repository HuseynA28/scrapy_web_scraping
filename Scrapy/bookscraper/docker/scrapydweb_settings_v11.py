import os

SCRAPYDWEB_BIND = '0.0.0.0'

ENABLE_AUTH = True
USERNAME = os.environ.get('USERNAME', 'admin')
PASSWORD = os.environ.get('PASSWORD', 'changeme')

SCRAPYD_SERVERS = [
    os.environ.get('SCRAPYD_SERVER', 'scrapyd.railway.internal:6800'),
]

ENABLE_LOGPARSER = False
LOCAL_SCRAPYD_LOGS_DIR = ''

SHOW_SCRAPYD_ITEMS = True
ENABLE_MONITOR = False