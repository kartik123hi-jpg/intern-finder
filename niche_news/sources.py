"""Fetchers that pull candidate articles from the web.

Every fetcher returns a list[Article] and never raises: a broken source is
logged and skipped so one bad feed can't kill the whole scan.
"""
from __future__ import annotations

import html
import logging
import re
import time
from datetime import datetime, timedelta, timezone
from email.utils import parsedate_to_datetime
from urllib.parse import quote_plus
from xml.etree import ElementTree as ET

import requests

from .models import Article, domain_of

log = logging.getLogger(__name__)

USER_AGENT = "niche-news-scanner/1.0 (+personal news digest)"
TIMEOUT = 20
_TAG = re.compile(r"<[^>]+>")


def _session() -> requests.Session:
    s = requests.Session()
    s.headers["User-Agent"] = USER_AGENT
    return s


def _clean(text: str | None) -> str:
    return re.sub(r"\s+", " ", html.unescape(_TAG.sub(" ", text or ""))).strip()


def _parse_date(value: str | None) -> datetime | None:
    if not value:
        return None
    value = value.strip()
    try:
        return parsedate_to_datetime(value)  # RFC 822 (RSS)
    except (TypeError, ValueError):
        pass
    try:
        return datetime.fromisoformat(value.replace("Z", "+00:00"))  # ISO 8601 (Atom)
    except ValueError:
        return None


# --------------------------------------------------------------------------- RSS / Atom

def _local(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def _child(el: ET.Element, *names: str) -> ET.Element | None:
    for c in el:
        if _local(c.tag) in names:
            return c
    return None


def parse_feed(xml_text: str | bytes, origin: str) -> list[Article]:
    """Parse RSS 2.0 or Atom with only the standard library."""
    try:
        root = ET.fromstring(xml_text)
    except ET.ParseError as e:
        log.warning("Could not parse feed %s: %s", origin, e)
        return []

    items = [e for e in root.iter() if _local(e.tag) in ("item", "entry")]
    out: list[Article] = []
    for it in items:
        title_el = _child(it, "title")
        title = _clean(title_el.text if title_el is not None else "")

        link = ""
        link_el = _child(it, "link")
        if link_el is not None:
            link = (link_el.get("href") or link_el.text or "").strip()
        if not title or not link:
            continue

        date_el = _child(it, "pubDate", "published", "updated", "date")
        summ_el = _child(it, "description", "summary", "content")
        # Google News puts the real publisher in <source url="...">
        src_el = _child(it, "source")
        publisher = domain_of(src_el.get("url", "")) if src_el is not None else ""

        out.append(
            Article(
                title=title,
                url=link,
                origin=origin,
                published=_parse_date(date_el.text if date_el is not None else None),
                summary=_clean(summ_el.text if summ_el is not None else "")[:600],
                publisher_domain=publisher,
            )
        )
    return out


def fetch_rss(urls: list[str], session: requests.Session | None = None) -> list[Article]:
    s = session or _session()
    out: list[Article] = []
    for url in urls:
        try:
            r = s.get(url, timeout=TIMEOUT)
            r.raise_for_status()
            out.extend(parse_feed(r.content, origin=f"rss:{domain_of(url)}"))
        except requests.RequestException as e:
            log.warning("RSS fetch failed for %s: %s", url, e)
    return out


# --------------------------------------------------------------------------- Google News

def fetch_google_news(
    queries: list[str], lookback_hours: int, lang: str = "en", country: str = "US",
    session: requests.Session | None = None,
) -> list[Article]:
    s = session or _session()
    days = max(1, round(lookback_hours / 24))
    out: list[Article] = []
    for q in queries:
        url = (
            f"https://news.google.com/rss/search?q={quote_plus(q)}+when:{days}d"
            f"&hl={lang}-{country}&gl={country}&ceid={country}:{lang}"
        )
        try:
            r = s.get(url, timeout=TIMEOUT)
            r.raise_for_status()
            for a in parse_feed(r.content, origin="googlenews"):
                # Google News titles end in " - Publisher"; strip it.
                a.title = re.sub(r"\s+-\s+[^-]{2,60}$", "", a.title)
                out.append(a)
        except requests.ConnectionError as e:
            log.warning("Source unreachable, skipping remaining queries: %s", e)
            return out
        except requests.RequestException as e:
            log.warning("Google News failed for %r: %s", q, e)
    return out


# --------------------------------------------------------------------------- Hacker News

def fetch_hackernews(
    queries: list[str], lookback_hours: int, session: requests.Session | None = None,
) -> list[Article]:
    s = session or _session()
    since = int(time.time() - lookback_hours * 3600)
    out: list[Article] = []
    for q in queries:
        try:
            r = s.get(
                "https://hn.algolia.com/api/v1/search_by_date",
                params={
                    "query": q,
                    "tags": "story",
                    "numericFilters": f"created_at_i>{since}",
                    "hitsPerPage": 50,
                },
                timeout=TIMEOUT,
            )
            r.raise_for_status()
            for h in r.json().get("hits", []):
                hn_link = f"https://news.ycombinator.com/item?id={h['objectID']}"
                out.append(
                    Article(
                        title=h.get("title") or "",
                        url=h.get("url") or hn_link,
                        origin="hackernews",
                        published=datetime.fromtimestamp(h["created_at_i"], timezone.utc),
                        engagement=(h.get("points") or 0) + (h.get("num_comments") or 0),
                        summary=f"HN discussion: {hn_link}",
                    )
                )
        except requests.ConnectionError as e:
            log.warning("Source unreachable, skipping remaining queries: %s", e)
            return out
        except (requests.RequestException, ValueError, KeyError) as e:
            log.warning("Hacker News failed for %r: %s", q, e)
    return out


# --------------------------------------------------------------------------- Reddit

def fetch_reddit(
    subreddits: list[str], queries: list[str], lookback_hours: int,
    session: requests.Session | None = None,
) -> list[Article]:
    """Search within the given subreddits (or all of Reddit if none given)."""
    s = session or _session()
    window = "day" if lookback_hours <= 24 else "week" if lookback_hours <= 168 else "month"
    cutoff = datetime.now(timezone.utc) - timedelta(hours=lookback_hours)
    targets = [f"r/{sr}" for sr in subreddits] or [""]
    out: list[Article] = []
    for target in targets:
        for q in queries:
            base = f"https://www.reddit.com/{target + '/' if target else ''}search.json"
            params = {"q": q, "sort": "new", "t": window, "limit": 50}
            if target:
                params["restrict_sr"] = "on"
            try:
                r = s.get(base, params=params, timeout=TIMEOUT)
                r.raise_for_status()
                for child in r.json().get("data", {}).get("children", []):
                    d = child["data"]
                    published = datetime.fromtimestamp(d["created_utc"], timezone.utc)
                    if published < cutoff:
                        continue
                    permalink = "https://www.reddit.com" + d["permalink"]
                    out.append(
                        Article(
                            title=d.get("title", ""),
                            url=d.get("url_overridden_by_dest") or permalink,
                            origin=f"reddit:{d.get('subreddit', '')}",
                            published=published,
                            engagement=(d.get("score") or 0) + (d.get("num_comments") or 0),
                            summary=_clean(d.get("selftext", ""))[:400] or permalink,
                        )
                    )
                time.sleep(1)  # be polite; Reddit rate-limits unauthenticated clients
            except requests.ConnectionError as e:
                log.warning("Source unreachable, skipping remaining queries: %s", e)
                return out
            except (requests.RequestException, ValueError, KeyError) as e:
                log.warning("Reddit failed for %s %r: %s", target or "all", q, e)
    return out
