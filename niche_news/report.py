"""Render ranked articles as Markdown or JSON."""
from __future__ import annotations

import json
from collections import defaultdict
from datetime import datetime, timezone

from .models import Article


def to_markdown(articles: list[Article], title: str = "Niche news digest") -> str:
    now = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    lines = [f"# {title}", f"_Generated {now} · {len(articles)} stories_", ""]
    if not articles:
        lines.append("Nothing new matched your topics this run.")
        return "\n".join(lines)

    by_topic: dict[str, list[Article]] = defaultdict(list)
    for a in articles:
        by_topic[a.matched_topics[0] if a.matched_topics else "other"].append(a)

    for topic, items in sorted(by_topic.items(), key=lambda kv: -kv[1][0].score):
        lines.append(f"## {topic}")
        for a in items:
            when = a.published.strftime("%b %d %H:%M") if a.published else "date unknown"
            meta = [f"score {a.score:.1f}", a.publisher_domain or a.origin, when]
            if a.engagement:
                meta.append(f"{a.engagement} engagement")
            lines.append(f"- **[{a.title}]({a.url})**  ")
            lines.append(f"  {' · '.join(meta)}  ")
            lines.append(f"  _matched: {', '.join(a.matched_terms)}_")
            if a.also_reported_by:
                lines.append(f"  _also reported by: {', '.join(a.also_reported_by[:6])}_")
        lines.append("")
    return "\n".join(lines)


def to_json(articles: list[Article]) -> str:
    return json.dumps(
        [
            {
                "title": a.title,
                "url": a.url,
                "score": a.score,
                "publisher": a.publisher_domain,
                "origin": a.origin,
                "published": a.published.isoformat() if a.published else None,
                "engagement": a.engagement,
                "topics": a.matched_topics,
                "matched_terms": a.matched_terms,
                "also_reported_by": a.also_reported_by,
                "summary": a.summary,
            }
            for a in articles
        ],
        indent=2,
    )
