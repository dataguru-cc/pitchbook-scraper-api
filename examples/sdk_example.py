"""PitchBook scraper API: DataGuru Python SDK example.

Runs DataGuru's PitchBook APIs and prints the JSON they return:
  - PitchBook Latest News: $0.0012 per successful request ($1.20 per 1,000)
  - PitchBook News Article Details: $0.0022 per successful request ($2.20 per 1,000)
  - PitchBook Profile Details: $0.0022 per successful request ($2.20 per 1,000)
  - PitchBook Profile Search: $0.0012 per successful request ($1.20 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py pitchbook-news-latest
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def pitchbook_news_latest(dg):
    """PitchBook Latest News: Get the latest PitchBook news articles and research reports on venture capital, private equity, M&A and credit, with headlines, topics, dates, summaries and article URLs."""
    return dg.call("pitchbook-news-latest")


def pitchbook_news_details(dg):
    """PitchBook News Article Details: Get a PitchBook news article or report page from its URL, including headline, sub-headline, authors, publish date, section, tags, lead image and full article text."""
    return dg.call(
        "pitchbook-news-details",
        article_url="https://pitchbook.com/news/articles/unicorn-startups-list-trends",
    )


def pitchbook_profile_details(dg):
    """PitchBook Profile Details: Get a company, investor or fund profile from its PitchBook profile URL, including description, quick facts, website, headquarters, industries and verticals, funding rounds, investors, investments and acquisitions, exits, competitors, subsidiaries, patents, related news and FAQs."""
    return dg.call(
        "pitchbook-profile-details",
        profile_url="https://pitchbook.com/profiles/company/54782-29",
    )


def pitchbook_profile_search(dg):
    """PitchBook Profile Search: Search PitchBook by company, investor or firm name and get matching profiles with their type, PitchBook ID, profile URL and logo."""
    return dg.call(
        "pitchbook-profile-search",
        query="stripe",
    )


EXAMPLES = {
    "pitchbook-news-latest": pitchbook_news_latest,
    "pitchbook-news-details": pitchbook_news_details,
    "pitchbook-profile-details": pitchbook_profile_details,
    "pitchbook-profile-search": pitchbook_profile_search,
}
DEFAULT = ['pitchbook-news-latest', 'pitchbook-news-details', 'pitchbook-profile-details', 'pitchbook-profile-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
