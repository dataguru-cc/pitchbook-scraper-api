# PitchBook Scraper API

Scrape PitchBook with a JSON API. This repo has working Python examples for DataGuru's PitchBook scraper APIs: PitchBook Latest News, PitchBook News Article Details, PitchBook Profile Details and PitchBook Profile Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0012 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## PitchBook APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [PitchBook Latest News](#pitchbook-latest-news) | Get the latest PitchBook news articles and research reports on venture capital, private equity, M&A and credit, with headlines, topics, dates, summaries and article URLs. | $0.0012 | [https://dataguru.cc/apis/pitchbook-news-latest/](https://dataguru.cc/apis/pitchbook-news-latest/) |
| [PitchBook News Article Details](#pitchbook-news-article-details) | Get a PitchBook news article or report page from its URL, including headline, sub-headline, authors, publish date, section, tags, lead image and full article text. | $0.0022 | [https://dataguru.cc/apis/pitchbook-news-details/](https://dataguru.cc/apis/pitchbook-news-details/) |
| [PitchBook Profile Details](#pitchbook-profile-details) | Get a company, investor or fund profile from its PitchBook profile URL, including description, quick facts, website, headquarters, industries and verticals, funding rounds, investors, investments and acquisitions, exits, competitors, subsidiaries, patents, related news and FAQs. | $0.0022 | [https://dataguru.cc/apis/pitchbook-profile-details/](https://dataguru.cc/apis/pitchbook-profile-details/) |
| [PitchBook Profile Search](#pitchbook-profile-search) | Search PitchBook by company, investor or firm name and get matching profiles with their type, PitchBook ID, profile URL and logo. | $0.0012 | [https://dataguru.cc/apis/pitchbook-profile-search/](https://dataguru.cc/apis/pitchbook-profile-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/pitchbook-scraper-api.git
cd pitchbook-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py pitchbook-news-latest
```

## Examples

Every example covers all 4 PitchBook APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O pitchbook.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### PitchBook Latest News

Get the latest PitchBook news articles and research reports on venture capital, private equity, M&A and credit, with headlines, topics, dates, summaries and article URLs.

- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/news/latest`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/pitchbook-news-latest/
- Documentation: https://dataguru.cc/documentation/pitchbook-news-latest/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of articles to return (1-60). Default: `20`. |
| `topic` | string | no | Optional news section, e.g. "venture-capital", "private-equity", "credit" or "artificial-intelligence". Leave empty for the main news page. |

**Response fields:** `topic`, `source_url`, `results_count`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pitchbook/news/latest" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "topic": "string",
  "source_url": "https://example.com/...",
  "results_count": 0,
  "results": [
    {
      "position": 0,
      "title": "string",
      "url": "https://example.com/...",
      "content_type": "string",
      "category": "string",
      "summary": "string",
      "date": "2026-01-01T12:00:00Z",
      "read_time": "string",
      "image": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PitchBook Latest News",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### PitchBook News Article Details

Get a PitchBook news article or report page from its URL, including headline, sub-headline, authors, publish date, section, tags, lead image and full article text.

- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/news/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/pitchbook-news-details/
- Documentation: https://dataguru.cc/documentation/pitchbook-news-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `article_url` | string | yes | Full PitchBook news article URL (e.g. https://pitchbook.com/news/articles/unicorn-startups-list-trends). |

**Response fields:** `url`, `content_type`, `title`, `subtitle`, `description`, `authors`, `published_at`, `modified_at`, `section`, `tags`, `image`, `image_alt`, `body`, `paragraphs`, `word_count`, `links`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pitchbook/news/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"article_url": "https://pitchbook.com/news/articles/unicorn-startups-list-trends"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "url": "https://example.com/...",
  "content_type": "string",
  "title": "string",
  "subtitle": "string",
  "description": "string",
  "authors": [
    {
      "name": "string",
      "url": "https://example.com/..."
    }
  ],
  "published_at": "2026-01-01T12:00:00Z",
  "modified_at": "2026-01-01T12:00:00Z",
  "section": "string",
  "tags": [
    "string"
  ],
  "image": "string",
  "image_alt": "string",
  "body": "string",
  "paragraphs": [
    "string"
  ],
  "word_count": 0,
  "links": [
    {
      "text": "string",
      "url": "https://example.com/..."
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PitchBook News Article Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### PitchBook Profile Details

Get a company, investor or fund profile from its PitchBook profile URL, including description, quick facts, website, headquarters, industries and verticals, funding rounds, investors, investments and acquisitions, exits, competitors, subsidiaries, patents, related news and FAQs.

- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/profiles/details`
- Price: $0.0022 per successful request ($2.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/pitchbook-profile-details/
- Documentation: https://dataguru.cc/documentation/pitchbook-profile-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `profile_url` | string | yes | Full PitchBook profile URL (e.g. https://pitchbook.com/profiles/company/54782-29). |

**Response fields:** `url`, `pitchbook_id`, `profile_kind`, `name`, `logo`, `description`, `overview`, `website`, `social_links`, `verticals`, `corporate_office`, `phone`, `address`, `general_information`, `funding_rounds`, `competitors`, `investors`, `investments`, `affiliates`, `patents`, `exits`, `funds`, `co_investors`, `benchmark`, `related_news`, `related_research`, `faqs`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pitchbook/profiles/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"profile_url": "https://pitchbook.com/profiles/company/54782-29"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "url": "https://example.com/...",
  "pitchbook_id": "1234567890",
  "profile_kind": "string",
  "name": "string",
  "logo": "string",
  "description": "string",
  "overview": {},
  "website": "string",
  "social_links": {},
  "verticals": [
    "string"
  ],
  "corporate_office": [
    "string"
  ],
  "phone": "string",
  "address": {
    "street": "string",
    "city": "string",
    "region": "string",
    "postal_code": "string",
    "country": "string"
  },
  "general_information": {},
  "funding_rounds": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "competitors": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "investors": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "investments": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "affiliates": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "patents": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "exits": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "funds": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "co_investors": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "benchmark": {
    "total": 0,
    "items": [
      {
        "profile_url": "https://example.com/..."
      }
    ]
  },
  "related_news": [
    {
      "title": "string",
      "summary": "string",
      "date": "2026-01-01T12:00:00Z",
      "url": "https://example.com/...",
      "image": "string"
    }
  ],
  "related_research": [
    {
      "title": "string",
      "date": "2026-01-01T12:00:00Z",
      "url": "https://example.com/..."
    }
  ],
  "faqs": [
    {
      "question": "string",
      "answer": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PitchBook Profile Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### PitchBook Profile Search

Search PitchBook by company, investor or firm name and get matching profiles with their type, PitchBook ID, profile URL and logo.

- Endpoint: `POST https://api.dataguru.cc/api/v1/pitchbook/profiles/search`
- Price: $0.0012 per successful request ($1.20 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/pitchbook-profile-search/
- Documentation: https://dataguru.cc/documentation/pitchbook-profile-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `limit` | integer | no | Maximum number of profiles to return from the page (1-15). Default: `15`. |
| `page` | integer | no | Results page to return (15 profiles per page). Default: `1`. |
| `query` | string | yes | Company, investor or firm name, e.g. "stripe" |

**Response fields:** `query`, `page`, `total_pages`, `results_count`, `results`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/pitchbook/profiles/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"query": "stripe"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "string",
  "page": 0,
  "total_pages": 0,
  "results_count": 0,
  "results": [
    {
      "position": 0,
      "name": "string",
      "profile_type": "string",
      "profile_kind": "string",
      "pitchbook_id": "1234567890",
      "url": "https://example.com/...",
      "logo": "string"
    }
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "PitchBook Profile Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
