"""Core data types."""
from __future__ import annotations

import re
from dataclasses import dataclass, field
from datetime import datetime, timezone
from urllib.parse import parse_qsl, urlencode, urlsplit, urlunsplit

_TRACKING_PARAMS = re.compile(r"^(utm_|fbclid|gclid|mc_|ref$|ref_src|cmpid|ocid)", re.I)


def canonical_url(url: str) -> str:
    """Normalise a URL so the same story from different links dedupes."""
    try:
        parts = urlsplit(url.strip())
    except ValueError:
        return url.strip()
    query = urlencode(
        [(k, v) for k, v in parse_qsl(parts.query) if not _TRACKING_PARAMS.match(k)]
    )
    host = parts.netloc.lower().removeprefix("www.")
    path = parts.path.rstrip("/") or "/"
    return urlunsplit(("https", host, path, query, ""))


def domain_of(url: str) -> str:
    try:
        return urlsplit(url).netloc.lower().removeprefix("www.")
    except ValueError:
        return ""


@dataclass
class Article:
    title: str
    url: str
    origin: str                      # which fetcher found it, e.g. "hackernews"
    published: datetime | None = None
    summary: str = ""
    engagement: int = 0              # points / upvotes / comments, where known
    publisher_domain: str = ""       # real publisher when url is a redirect (Google News)

    # Filled in by the ranker
    score: float = 0.0
    matched_topics: list[str] = field(default_factory=list)
    matched_terms: list[str] = field(default_factory=list)
    also_reported_by: list[str] = field(default_factory=list)

    def __post_init__(self) -> None:
        if self.published and self.published.tzinfo is None:
            self.published = self.published.replace(tzinfo=timezone.utc)
        if not self.publisher_domain:
            self.publisher_domain = domain_of(self.url)

    @property
    def key(self) -> str:
        return canonical_url(self.url)
