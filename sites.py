"""The pages the round trip study visits, and the robots.txt check it applies.

The study ran on these 51 pages. results/curl_study.json holds the 47 that passed
robots_ok() when it ran, in the same order as commands/01-47.
"""
import urllib.robotparser
from urllib.parse import urlparse

import requests

SITES = [
    ("practice", "https://quotes.toscrape.com/js/"),
    ("practice", "https://quotes.toscrape.com/scroll"),
    ("practice", "https://quotes.toscrape.com/js-delayed/"),
    ("practice", "https://www.scrapethissite.com/pages/ajax-javascript/"),
    ("practice", "https://www.scrapethissite.com/pages/forms/"),
    ("practice", "https://books.toscrape.com/"),
    ("practice", "https://quotes.toscrape.com/"),
    ("docs", "https://react.dev/learn"),
    ("docs", "https://vuejs.org/guide/introduction.html"),
    ("docs", "https://angular.dev/overview"),
    ("docs", "https://nextjs.org/docs"),
    ("docs", "https://svelte.dev/docs/svelte/overview"),
    ("docs", "https://docs.astro.build/en/getting-started/"),
    ("docs", "https://tailwindcss.com/docs/installation/using-vite"),
    ("docs", "https://vite.dev/guide/"),
    ("docs", "https://docs.python.org/3/library/asyncio.html"),
    ("docs", "https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API"),
    ("catalog", "https://demo.vercel.store/"),
    ("catalog", "https://www.allbirds.com/collections/mens"),
    ("catalog", "https://www.gymshark.com/collections/all-products"),
    ("catalog", "https://store.steampowered.com/search/?term=strategy"),
    ("catalog", "https://www.ikea.com/us/en/cat/sofas-fu003/"),
    ("catalog", "https://www2.hm.com/en_us/men/products/view-all.html"),
    ("catalog", "https://www.target.com/s?searchTerm=headphones"),
    ("catalog", "https://www.newegg.com/p/pl?d=ssd"),
    ("catalog", "https://www.etsy.com/search?q=lamp"),
    ("news", "https://news.ycombinator.com/"),
    ("news", "https://www.bbc.com/news"),
    ("news", "https://www.theverge.com/"),
    ("news", "https://techcrunch.com/"),
    ("news", "https://www.theguardian.com/international"),
    ("news", "https://www.reuters.com/"),
    ("news", "https://www.nytimes.com/"),
    ("community", "https://github.com/trending"),
    ("community", "https://stackoverflow.com/questions"),
    ("community", "https://dev.to/"),
    ("community", "https://www.producthunt.com/"),
    ("community", "https://pypi.org/project/requests/"),
    ("community", "https://www.npmjs.com/package/express"),
    ("community", "https://crates.io/crates/serde"),
    ("community", "https://hub.docker.com/_/python"),
    ("data", "https://coinmarketcap.com/"),
    ("data", "https://www.coingecko.com/"),
    ("data", "https://finance.yahoo.com/quote/AAPL/"),
    ("data", "https://www.tradingview.com/markets/"),
    ("data", "https://weather.com/weather/today/l/USNY0996:1:US"),
    ("data", "https://www.imdb.com/chart/top/"),
    ("listings", "https://www.indeed.com/jobs?q=python"),
    ("listings", "https://www.glassdoor.com/Job/python-jobs-SRCH_KO0,6.htm"),
    ("listings", "https://remoteok.com/"),
    ("listings", "https://www.zillow.com/homes/for_sale/"),
]


def robots_ok(url):
    p = urlparse(url)
    rp = urllib.robotparser.RobotFileParser()
    try:
        r = requests.get(f"{p.scheme}://{p.netloc}/robots.txt", timeout=10, headers={"User-Agent": "Mozilla/5.0"})
        if r.status_code >= 400:
            return True
        rp.parse(r.text.splitlines())
        return rp.can_fetch("*", url)
    except Exception:
        return True
