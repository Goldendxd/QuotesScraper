# QuoteScraper

A Scrapy spider project for scraping quotes from [quotes.toscrape.com](https://quotes.toscrape.com).

## Setup

```powershell
cd QuoteScraper
python -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

## Run the spider

```powershell
scrapy crawl quotescraper
```

Export results to JSON:

```powershell
scrapy crawl quotescraper -O quotes.json
```

## Project structure

```text
QuoteScraper/
  scrapy.cfg
  QuoteScraper/
    settings.py
    items.py
    pipelines.py
    middlewares.py
    spiders/
      quotescraper.py
```
