# Scrapyd + ScrapydWeb in Docker

Runs Scrapyd (spider runner) and ScrapydWeb (dashboard) in containers,
avoiding all Python-version conflicts on your host machine.

## Files
- `Dockerfile.scrapyd`      — Scrapyd on Python 3.10
- `Dockerfile.scrapydweb`   — ScrapydWeb on Python 3.8
- `scrapyd.conf`            — Scrapyd config (binds to 0.0.0.0)
- `scrapydweb_settings_v10.py` — dashboard config (points at scrapyd container)
- `docker-compose.yml`      — ties both together

## Start
    docker compose up -d --build

- Dashboard:   http://localhost:5000   (login: admin / changeme)
- Scrapyd API: http://localhost:6800

## Deploy your spider to Scrapyd
From your Scrapy project folder (with scrapy.cfg), set the deploy URL to
http://localhost:6800 in scrapy.cfg, then:

    pip install scrapyd-client
    scrapyd-deploy

Then use the dashboard to schedule / run / monitor.

## Stop
    docker compose down

## Notes
- Change USERNAME / PASSWORD in scrapydweb_settings_v10.py before real use.
- Data (eggs, logs, dbs) persists in ./data on your host.
