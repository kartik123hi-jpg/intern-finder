from datetime import datetime, timedelta, timezone

from niche_news.models import Article, canonical_url
from niche_news.ranker import Ranker, Topic
from niche_news.sources import parse_feed
from niche_news.store import SeenStore

NOW = datetime(2026, 12, 15, 12, tzinfo=timezone.utc)

RSS = b"""<?xml version="1.0"?><rss version="2.0"><channel>
<item><title>Big lab ships open-weight model with 4-bit quantization - Some Blog</title>
<link>https://example.com/a?utm_source=x</link>
<pubDate>Tue, 15 Dec 2026 10:00:00 GMT</pubDate>
<description>&lt;p&gt;Runs in llama.cpp&lt;/p&gt;</description>
<source url="https://simonwillison.net">Simon Willison</source></item>
<item><title>No link here</title></item>
</channel></rss>"""

ATOM = b"""<?xml version="1.0"?><feed xmlns="http://www.w3.org/2005/Atom">
<entry><title>Logical qubits hit new milestone</title>
<link href="https://quantamagazine.org/q"/><updated>2026-12-14T08:00:00Z</updated>
<summary>Error correction result</summary></entry></feed>"""


def topics():
    return [
        Topic.from_config("ai", {"keywords": {"open-weight": 3, "quantization": 2, "llama.cpp": 3},
                                 "min_score": 2}),
        Topic.from_config("quantum", {"keywords": ["qubit", "error correction"],
                                      "exclude": ["stock tip"], "min_score": 1}),
    ]


def test_canonical_url_strips_tracking_and_www():
    assert canonical_url("http://www.Ex.com/a/?utm_source=x&id=3#frag") == "https://ex.com/a?id=3"


def test_parse_rss_and_atom():
    rss = parse_feed(RSS, "rss:test")
    assert len(rss) == 1
    assert rss[0].publisher_domain == "simonwillison.net"
    assert rss[0].summary == "Runs in llama.cpp"
    assert rss[0].published == datetime(2026, 12, 15, 10, tzinfo=timezone.utc)

    atom = parse_feed(ATOM, "rss:quanta")
    assert atom[0].url == "https://quantamagazine.org/q"
    assert atom[0].published.day == 14


def test_parse_bad_feed_returns_empty():
    assert parse_feed(b"<not xml", "x") == []


def test_relevance_plurals_title_weight_and_exclude():
    r = Ranker(topics())
    score, t, terms = r.relevance(Article("Two qubits entangled", "https://x.com/1", "t"))
    assert t == ["quantum"] and terms == ["qubit"] and score == 2
    _, t, _ = r.relevance(Article("Qubit stock tip", "https://x.com/2", "t"))
    assert t == []
    _, t, _ = r.relevance(Article("Unrelated gardening news", "https://x.com/3", "t"))
    assert t == []


def test_clustering_corroboration_and_niche_boost():
    r = Ranker(topics(), mainstream_domains=["cnn.com"], niche_domains=["niche.dev"])
    t = NOW - timedelta(hours=2)
    arts = [
        Article("Startup releases open-weight model with quantization", "https://cnn.com/x", "g", t),
        Article("Startup releases open-weight model, quantization included", "https://niche.dev/y", "g", t),
        Article("Open-weight model lone report", "https://other.org/z", "g", t),
    ]
    ranked = r.rank(arts, now=NOW)
    assert len(ranked) == 2
    top = ranked[0]
    assert top.publisher_domain == "niche.dev"          # niche source chosen as lead
    assert top.also_reported_by == ["cnn.com"]
    assert top.score > ranked[1].score                   # corroborated story ranks higher


def test_recency_decay():
    r = Ranker(topics(), half_life_hours=24)
    fresh = Article("Qubit news", "https://a.com/1", "g", NOW)
    old = Article("Qubit report", "https://b.com/2", "g", NOW - timedelta(hours=48))
    ranked = r.rank([old, fresh], now=NOW)
    assert ranked[0].url == "https://a.com/1"
    assert abs(ranked[1].score / ranked[0].score - 0.25) < 0.01


def test_seen_store(tmp_path):
    s = SeenStore(tmp_path / "s.db")
    a = Article("Qubit", "https://www.a.com/x?utm_medium=1", "g")
    assert s.is_new(a)
    s.mark([a])
    assert not s.is_new(Article("Qubit", "https://a.com/x", "g"))
