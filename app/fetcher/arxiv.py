import feedparser
from datetime import datetime
from urllib.parse import quote

from app.models.paper import Paper

ARXIV_URL = "http://export.arxiv.org/api/query?"


def build_query(topics):
    query = " OR ".join(topics)
    return quote(query)


def fetch_arxiv_papers(topics, max_results=50):
    query = build_query(topics)

    url = (
        f"{ARXIV_URL}search_query=all:{query}"
        f"&start=0"
        f"&max_results={max_results}"
        f"&sortBy=submittedDate"
        f"&sortOrder=descending"
    )

    print(f"\n🔍 Fetching from arXiv:\n{url}\n")

    feed = feedparser.parse(url)

    papers = []

    for entry in feed.entries:
        paper = Paper(
            title=entry.title.strip(),
            link=entry.link,
            pdf_link=entry.link.replace("abs", "pdf"),
            summary=entry.summary.strip(),
            published=entry.published,
            source="arXiv",
            fetched_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        )
        papers.append(paper)

    return papers
