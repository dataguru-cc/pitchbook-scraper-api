# PitchBook Scraper API

Scrape PitchBook with a JSON API. This repo has working Python examples for DataGuru's PitchBook scraper APIs: PitchBook Latest News, PitchBook News Article Details, PitchBook Profile Details and PitchBook Profile Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0031 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## PitchBook APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [PitchBook Latest News](#pitchbook-latest-news) | Get the latest PitchBook news articles and research reports on venture capital, private equity, M&A and credit, with headlines, topics, dates, summaries and article URLs. | $0.0031 | [https://dataguru.cc/apis/pitchbook-news-latest/](https://dataguru.cc/apis/pitchbook-news-latest/) |
| [PitchBook News Article Details](#pitchbook-news-article-details) | Get a PitchBook news article or report page from its URL, including headline, sub-headline, authors, publish date, section, tags, lead image and full article text. | $0.0031 | [https://dataguru.cc/apis/pitchbook-news-details/](https://dataguru.cc/apis/pitchbook-news-details/) |
| [PitchBook Profile Details](#pitchbook-profile-details) | Get a company, investor or fund profile from its PitchBook profile URL, including description, quick facts, website, headquarters, industries and verticals, funding rounds, investors, investments and acquisitions, exits, competitors, subsidiaries, patents, related news and FAQs. | $0.0031 | [https://dataguru.cc/apis/pitchbook-profile-details/](https://dataguru.cc/apis/pitchbook-profile-details/) |
| [PitchBook Profile Search](#pitchbook-profile-search) | Search PitchBook by company, investor or firm name and get matching profiles with their type, PitchBook ID, profile URL and logo. | $0.0031 | [https://dataguru.cc/apis/pitchbook-profile-search/](https://dataguru.cc/apis/pitchbook-profile-search/) |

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
- Price: $0.0031 per successful request ($3.10 per 1,000)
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
  "topic": null,
  "source_url": "https://pitchbook.com/news",
  "results_count": 20,
  "results": [
    {
      "position": 5,
      "title": "94% of AI assistant funding is in startups Big Tech could copy today",
      "url": "https://pitchbook.com/news/articles/94-of-ai-assistant-funding-is-in-startups-big-tech-could-copy-today",
      "content_type": "article",
      "category": "AI & ML",
      "summary": null,
      "date": "Today",
      "read_time": "2 min read",
      "image": null
    },
    {
      "position": 11,
      "title": "Artificial Intelligence Outlook: Generational Opportunities Emerge—Our Top 12 Investment Ideas",
      "url": "https://pitchbook.com/news/reports/2027-artificial-intelligence-outlook-generational-opportunities-emerge-our-top-12-investment-ideas",
      "content_type": "report",
      "category": "AI Outlook",
      "summary": "Our 2027 Artificial Intelligence Outlook identifies the top AI subsectors to watch within our emerging technology verticals in the upcoming year.",
      "date": "November 23rd, 2026",
      "read_time": null,
      "image": "https://pitchbook.brightspotcdn.com/dims4/default/5734517/2147483647/strip/true/crop/1650x2200+50+0/resize/375x500!/quality/90/?url=https%3A%2F%2Fk2-prod-pitchbook-prod.s3.us-east-1.amazonaws.com%2Fbrightspot%2F8e%2Ff6%2F531ad7c548a19c32015de540bc7c%2F2027-outlooks-ai-socials-1700x2200-vertical-cover.png"
    },
    {
      "position": 12,
      "title": "Sector-by-Sector PE Outlook",
      "url": "https://pitchbook.com/news/reports/2027-sector-by-sector-pe-outlook",
      "content_type": "report",
      "category": "Industry PE Outlook",
      "summary": "Our 2027 Sector-by-Sector PE Outlook forecasts trends that will shape PE-backed industries in the upcoming year.",
      "date": "November 23rd, 2026",
      "read_time": null,
      "image": "https://pitchbook.brightspotcdn.com/dims4/default/0537d18/2147483647/strip/true/crop/1650x2200+0+0/resize/375x500!/quality/90/?url=https%3A%2F%2Fk2-prod-pitchbook-prod.s3.us-east-1.amazonaws.com%2Fbrightspot%2Fbb%2Fb8%2Ff76c43044237a6f8c3883d094cc5%2F2027-outlooks-industry-pe-socials-1700x2200-vertical-cover.png"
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
- Price: $0.0031 per successful request ($3.10 per 1,000)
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
  "url": "https://pitchbook.com/news/articles/unicorn-startups-list-trends",
  "content_type": "article",
  "title": "Unicorn companies tracker",
  "subtitle": "Our global unicorn tracker allows you to see all the billion-dollar companies formed since 2016. Explore trends in unicorn formation by filtering for geography or date.",
  "description": "Meet the latest billion-dollar startups. Explore trends in unicorn formation over time, by industry and location.",
  "authors": [
    {
      "name": "Jordan Rubio",
      "url": "https://pitchbook.com/news/author/jordan-rubio"
    }
  ],
  "published_at": "2026-12-01T18:00:00",
  "modified_at": "2026-12-01T20:52:25.091",
  "section": "Dashboards & Tools",
  "tags": [
    "Startups",
    "Unicorns",
    "Venture Capital",
    "Data Visualization",
    "VC Valuations"
  ],
  "image": "https://pitchbook.brightspotcdn.com/dims4/default/70f90ee/2147483647/strip/true/crop/1000x563+0+29/resize/1440x810!/quality/90/?url=https%3A%2F%2Fk2-prod-pitchbook-prod.s3.us-east-1.amazonaws.com%2Fbrightspot%2F08%2F75%2F1fec9cbfd324df07dbf3cf46c164%2Funi1000.jpg",
  "image_alt": "uni1000.jpg",
  "body": "PitchBook’s unicorn tracker contains all new unicorn companies formed since the beginning of 2016. Explore trends in unicorn formation by filtering the chart below by time period or geography. Click on any bar to see the list of unicorns that were created in that period.\n\nWhat is a unicorn company?\n\nThe term unicorn usually describes startups that are valued at more than $1 billion . But that…",
  "paragraphs": [
    "PitchBook’s unicorn tracker contains all new unicorn companies formed since the beginning of 2016. Explore trends in unicorn formation by filtering the chart below by time period or geography. Click on any bar to see the list of unicorns that were created in that period.",
    "What is a unicorn company?",
    "The term unicorn usually describes startups that are valued at more than $1 billion . But that definition has its pitfalls—after all, who decides what qualifies as a startup?",
    "For that reason, PitchBook defines a unicorn more narrowly as a venture-backed company that raised a round at post-money valuation of $1 billion or more. We stop considering the company a unicorn if it is no longer venture-backed because it goes public or is acquired, or if its valuation falls below the $1 billion threshold—for example, because it went out of business or had a down round.",
    "How many unicorn companies are there in the world?"
  ],
  "word_count": 580,
  "links": [
    {
      "text": "startups that are valued at more than $1 billion",
      "url": "https://pitchbook.com/blog/what-is-a-unicorn"
    },
    {
      "text": "Cowboy Ventures",
      "url": "https://pitchbook.com/profiles/investor/54892-09"
    },
    {
      "text": "Facebook",
      "url": "https://pitchbook.com/profiles/company/10695-52"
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
- Price: $0.0031 per successful request ($3.10 per 1,000)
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
  "url": "https://pitchbook.com/profiles/company/54782-29",
  "pitchbook_id": "54782-29",
  "profile_kind": "company",
  "name": "Stripe",
  "logo": "https://image.pitchbook.com/myiyrcWQFQ4FmsDfgLyHzNw9QYK1769706917290_200x200",
  "description": "Developer of an online financial infrastructure platform designed to accept payments, grow revenue, and accelerate new business opportunities. The company offers a developer-centric, API-driven payments platform that simplifies payment infrastructure complexity and provides a suite of ancillary commerce enablement and financial services products, enabling companies to accept payments, send…",
  "overview": {
    "year_founded": "2010",
    "status": "Private",
    "employees": "10,000",
    "latest_deal_type": "Debt",
    "latest_deal_amount": "$418K",
    "investors": "166"
  },
  "website": "http://www.stripe.com",
  "social_links": {
    "linkedin": "https://www.linkedin.com/company/stripe",
    "x": "https://twitter.com/stripe",
    "facebook": "https://www.facebook.com/StripeHQ"
  },
  "verticals": [
    "SaaS",
    "Artificial Intelligence & Machine Learning",
    "FinTech",
    "Mobile"
  ],
  "corporate_office": [
    "354 Oyster Point Boulevard",
    "South San Francisco, CA 94080",
    "United States"
  ],
  "phone": null,
  "address": {
    "street": "354 Oyster Point Boulevard",
    "city": "South San Francisco",
    "region": "California",
    "postal_code": "94080",
    "country": "United States"
  },
  "general_information": {
    "formerly_known_as": "DevPayments, HGSC, SlashDevSlashFinance",
    "ownership_status": "Privately Held (backing)",
    "financing_status": "Venture Capital-Backed",
    "primary_industry": "Other Financial Services",
    "other_industries": "Financial Software"
  },
  "funding_rounds": {
    "total": 10,
    "items": [
      {
        "deal_type": "30. Debt - General",
        "date": null,
        "amount": "$418K",
        "raised_to_date": null,
        "post_val": null,
        "status": "Completed",
        "stage": "Profitable",
        "profile_url": null
      },
      {
        "deal_type": "22. Later Stage VC",
        "date": "08-Jan-2024",
        "amount": null,
        "raised_to_date": "$9.7B",
        "post_val": null,
        "status": "Completed",
        "stage": "Generating Revenue",
        "profile_url": null
      }
    ]
  },
  "competitors": {
    "total": 120,
    "items": [
      {
        "company_name": "Payscout",
        "financing_status": "Venture Capital-Backed",
        "location": "Sherman Oaks, CA",
        "employees": null,
        "total_raised": null,
        "last_financing_date_type": null,
        "last_financing_amount": null,
        "profile_url": "https://pitchbook.com/profiles/company/96534-82"
      },
      {
        "company_name": "Matchmove",
        "financing_status": "Venture Capital-Backed",
        "location": "Singapore, Singapore",
        "employees": null,
        "total_raised": null,
        "last_financing_date_type": null,
        "last_financing_amount": null,
        "profile_url": "https://pitchbook.com/profiles/company/89601-85"
      }
    ]
  },
  "patents": {
    "total": 5,
    "items": [
      {
        "publication_id": "US-12725150-B1",
        "patent_title": "Systems and methods for controlling execution of operations across services distributed in networked environments via network operation protocols",
        "status": "Active",
        "first_filing_date": "10-Dec-2025",
        "technology_cpc": null,
        "citations": null,
        "profile_url": null
      },
      {
        "publication_id": "US-20260300467-A1",
        "patent_title": "Systems and methods for configuration of execution of authorization processes for access to a distributed service system",
        "status": "Pending",
        "first_filing_date": "31-Mar-2025",
        "technology_cpc": "G06F21/44",
        "citations": null,
        "profile_url": null
      }
    ]
  },
  "investors": {
    "total": 166,
    "items": [
      {
        "investor_name": "Irving Investors",
        "investor_type": "Growth/Expansion",
        "holding": "Minority",
        "investor_since": null,
        "participating_rounds": null,
        "profile_url": null
      },
      {
        "investor_name": "Robinhood Ventures (Menlo Park)",
        "investor_type": "Venture Capital",
        "holding": "Minority",
        "investor_since": null,
        "participating_rounds": null,
        "profile_url": null
      }
    ]
  },
  "investments": {
    "total": 137,
    "items": [
      {
        "company_name": "ArchAstro",
        "deal_date": "30-Nov-2026",
        "deal_type": "Merger/Acquisition",
        "deal_size": null,
        "industry": "Business/Productivity Software",
        "lead_partner": null,
        "profile_url": "https://pitchbook.com/profiles/company/1505162-08"
      },
      {
        "company_name": "OpenRouter",
        "deal_date": "10-Nov-2026",
        "deal_type": "Merger/Acquisition",
        "deal_size": null,
        "industry": "Business/Productivity Software",
        "lead_partner": null,
        "profile_url": "https://pitchbook.com/profiles/company/593134-93"
      }
    ]
  },
  "affiliates": {
    "total": 20,
    "items": [
      {
        "name": "ArchAstro",
        "industry": null,
        "location": "Seattle, WA",
        "year_founded": "2026",
        "profile_url": "https://pitchbook.com/profiles/company/1505162-08"
      },
      {
        "name": "OpenRouter",
        "industry": null,
        "location": "New York, NY",
        "year_founded": "2023",
        "profile_url": "https://pitchbook.com/profiles/company/593134-93"
      }
    ]
  },
  "related_news": [
    {
      "title": "Stripe’s $7B+ OpenRouter deal signals shift to AI plumbing",
      "summary": "With its latest AI acquisition, Stripe is proving the fintech AI playbook is all about owning the infrastructure stack.",
      "date": "Aug 19, 2026",
      "url": "https://pitchbook.com/news/articles/stripes-openrouter-deal-shift-to-ai-plumbing",
      "image": "https://pitchbook.brightspotcdn.com/52/45/bf6a20254db08fb6318674915994/gettyimages-1322377127.jpg"
    },
    {
      "title": "Stripe and Advent's bid for PayPal is not irresistible",
      "summary": "The bid values the business at 7x EBITDA, less than has been paid for weaker payments businesses.",
      "date": "Jul 15, 2026",
      "url": "https://pitchbook.com/news/articles/stripe-and-advents-bid-for-paypal-is-not-irresistible",
      "image": "https://pitchbook.brightspotcdn.com/aa/77/29d94a3640cd935f0949763e4411/gettyimages-2262985909.jpg"
    },
    {
      "title": "The world's most valuable VC-backed companies",
      "summary": "The PitchBook 100 is a ranking of the highest-valued venture-capital-backed companies along with recent secondary pricing data",
      "date": "Oct 2, 2026",
      "url": "https://pitchbook.com/news/articles/pitchbook-100-most-valuable-vc-backed-startup-companies",
      "image": "https://pitchbook.brightspotcdn.com/6d/d3/45ba2ea44a78ad4900e1d24a9dd1/data-tools-vcunicorns-euro-header-image.png"
    }
  ],
  "related_research": [
    {
      "title": "AI Report: Fundraising Surpasses $500 Billion in 2026, a New Record",
      "date": "November 4, 2026",
      "url": "https://pitchbook.com/news/reports/q3-2026-ai-report-fundraising-surpasses-500-billion-in-2026-a-new-record"
    },
    {
      "title": "Fintech Report: A Selective Investment Environment Favoring AI-Native Bets",
      "date": "October 22, 2026",
      "url": "https://pitchbook.com/news/reports/q3-2026-fintech-report-a-selective-investment-environment-favoring-ai-native-bets"
    },
    {
      "title": "Enterprise SaaS Report: VC Funding Rebounds Beneath Quarter's Headline Decline",
      "date": "August 3, 2026",
      "url": "https://pitchbook.com/news/reports/q2-2026-enterprise-saas-report-vc-funding-rebounds-beneath-quarters-headline-decline"
    }
  ],
  "faqs": [
    {
      "question": "When was Stripe founded?",
      "answer": "Stripe was founded in 2010."
    },
    {
      "question": "Where is Stripe headquartered?",
      "answer": "Stripe is headquartered in South San Francisco, CA."
    },
    {
      "question": "What is the size of Stripe?",
      "answer": "Stripe has 10,000 total employees."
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
- Price: $0.0031 per successful request ($3.10 per 1,000)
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
  "query": "stripe",
  "page": 1,
  "total_pages": 8,
  "results_count": 15,
  "results": [
    {
      "position": 1,
      "name": "Stripe Theory",
      "profile_type": "Company",
      "profile_kind": "company",
      "pitchbook_id": "439834-78",
      "url": "https://pitchbook.com/profiles/company/439834-78",
      "logo": "https://image.pitchbook.com/llGaQS51jLDbvGoisogvTOq35qI1785304888993_200x200"
    },
    {
      "position": 2,
      "name": "Stripe Communications",
      "profile_type": "Company",
      "profile_kind": "company",
      "pitchbook_id": "144558-37",
      "url": "https://pitchbook.com/profiles/company/144558-37",
      "logo": "https://image.pitchbook.com/0Jsg5eWOQYbBxfffq2BLiSlDz9Q1682670529792_200x200"
    },
    {
      "position": 3,
      "name": "Stripe",
      "profile_type": "Company",
      "profile_kind": "company",
      "pitchbook_id": "54782-29",
      "url": "https://pitchbook.com/profiles/company/54782-29",
      "logo": "https://image.pitchbook.com/myiyrcWQFQ4FmsDfgLyHzNw9QYK1769706917290_200x200"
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Skyscanner](https://github.com/dataguru-cc/skyscanner-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
