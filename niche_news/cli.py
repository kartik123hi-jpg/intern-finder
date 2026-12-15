"""Command-line entry point.

    python -m niche_news --config config.yaml
    python -m niche_news --config config.yaml --watch 60   # rescan every 60 min
"""
from __future__ import annotations

import argparse
import logging
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

from . import sources
from .models import Article
from .ranker import Ranker, Topic
from .report import to_json, to_markdown
from .store import SeenStore

log = logging.getLogger("niche_news")


def load_config(path: str | Path) -> dict:
    with open(path, encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def build_queries(cfg: dict, topics: list[Topic]) -> list[str]:
    """Search queries: explicit per-topic `queries`, else each topic's top keywords."""
    queries: list[str] = []
    for name, tcfg in (cfg.get("topics") or {}).items():
        if tcfg.get("queries"):
            queries.extend(tcfg["queries"])
        else:
            t = next(t for t in topics if t.name == name)
            top = sorted(t.keywords.items(), key=lambda kv: -kv[1])[:3]
            queries.extend(f'"{k}"' if " " in k else k for k, _ in top)
    return list(dict.fromkeys(queries))  # dedupe, keep order


def collect(cfg: dict, queries: list[str]) -> list[Article]:
    src = cfg.get("sources", {})
    hours = int(cfg.get("lookback_hours", 48))
    jobs = []
    with ThreadPoolExecutor(max_workers=4) as pool:
        if src.get("rss"):
            jobs.append(pool.submit(sources.fetch_rss, src["rss"]))
        if src.get("google_news", True):
            jobs.append(pool.submit(sources.fetch_google_news, queries, hours))
        if src.get("hackernews", True):
            jobs.append(pool.submit(sources.fetch_hackernews, queries, hours))
        reddit = src.get("reddit")
        if reddit:
            subs = reddit.get("subreddits", []) if isinstance(reddit, dict) else []
            jobs.append(pool.submit(sources.fetch_reddit, subs, queries, hours))
        articles = [a for j in jobs for a in j.result()]
    log.info("Fetched %d raw articles from %d sources", len(articles), len(jobs))
    return articles


def run_once(cfg: dict, args: argparse.Namespace) -> list[Article]:
    topics = [Topic.from_config(n, t) for n, t in (cfg.get("topics") or {}).items()]
    if not topics:
        sys.exit("No topics defined in config.")
    r = cfg.get("ranking", {})
    ranker = Ranker(
        topics,
        mainstream_domains=cfg.get("mainstream_domains", []),
        niche_domains=cfg.get("niche_domains", []),
        mainstream_penalty=r.get("mainstream_penalty", 0.6),
        niche_boost=r.get("niche_boost", 1.4),
        half_life_hours=r.get("half_life_hours", 36),
        cluster_threshold=r.get("cluster_threshold", 0.5),
    )

    raw = collect(cfg, build_queries(cfg, topics))
    ranked = ranker.rank(raw)

    store = None if args.no_memory else SeenStore(args.db)
    if store:
        ranked = [a for a in ranked if store.is_new(a)]
    min_score = float(r.get("min_final_score", 0.5))
    top = [a for a in ranked if a.score >= min_score][: args.limit]

    out = to_json(top) if args.format == "json" else to_markdown(top)
    if args.output:
        Path(args.output).write_text(out, encoding="utf-8")
        log.info("Wrote %d stories to %s", len(top), args.output)
    else:
        print(out)

    if store:
        store.mark(top)
        store.prune()
        store.close()
    return top


def main(argv: list[str] | None = None) -> None:
    p = argparse.ArgumentParser(description="Scan the web for niche, high-signal news.")
    p.add_argument("--config", default="config.yaml")
    p.add_argument("--limit", type=int, default=25, help="max stories in the digest")
    p.add_argument("--format", choices=["markdown", "json"], default="markdown")
    p.add_argument("--output", "-o", help="write digest to a file instead of stdout")
    p.add_argument("--db", default="seen.sqlite3", help="memory of already-reported stories")
    p.add_argument("--no-memory", action="store_true", help="show stories even if seen before")
    p.add_argument("--watch", type=float, metavar="MINUTES", help="rescan on an interval")
    p.add_argument("-v", "--verbose", action="store_true")
    args = p.parse_args(argv)

    logging.basicConfig(
        level=logging.INFO if args.verbose else logging.WARNING,
        format="%(asctime)s %(levelname)s %(message)s",
    )
    cfg = load_config(args.config)

    if not args.watch:
        run_once(cfg, args)
        return
    while True:
        try:
            run_once(cfg, args)
        except Exception:  # keep the watcher alive through transient failures
            log.exception("Scan failed")
        time.sleep(args.watch * 60)


if __name__ == "__main__":
    main()
