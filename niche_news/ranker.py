"""Relevance matching, clustering and scoring.

Score = relevance x engagement x corroboration x niche x recency

* relevance     - weighted keyword hits (title hits count double)
* engagement    - log-scaled HN points / Reddit upvotes / comments
* corroboration - how many *independent* domains report the same story
* niche         - boost small/specialist outlets, damp mainstream ones
* recency       - exponential decay with a configurable half-life
"""
from __future__ import annotations

import math
import re
from dataclasses import dataclass, field
from datetime import datetime, timezone

from .models import Article

_WORD = re.compile(r"[a-z0-9][a-z0-9+#.\-]*")
_STOP = set(
    "a an the and or of to in on for with at by from as is are was were be been it its "
    "this that these those new how why what who after over into about says say via vs".split()
)


@dataclass
class Topic:
    name: str
    keywords: dict[str, float]               # term -> weight
    exclude: list[str] = field(default_factory=list)
    min_score: float = 1.0

    @classmethod
    def from_config(cls, name: str, cfg: dict) -> "Topic":
        kws = cfg.get("keywords", {})
        if isinstance(kws, list):            # allow a plain list (all weight 1)
            kws = {k: 1.0 for k in kws}
        return cls(
            name=name,
            keywords={k.lower(): float(v) for k, v in kws.items()},
            exclude=[e.lower() for e in cfg.get("exclude", [])],
            min_score=float(cfg.get("min_score", 1.0)),
        )


def _term_regex(term: str) -> re.Pattern:
    # Whole-word / whole-phrase match, tolerant of simple plurals.
    return re.compile(r"(?<![a-z0-9])" + re.escape(term) + r"(?:s|es)?(?![a-z0-9])", re.I)


class Ranker:
    def __init__(
        self,
        topics: list[Topic],
        mainstream_domains: list[str] | None = None,
        niche_domains: list[str] | None = None,
        mainstream_penalty: float = 0.6,
        niche_boost: float = 1.4,
        half_life_hours: float = 36.0,
        cluster_threshold: float = 0.5,
    ) -> None:
        self.topics = topics
        self.mainstream = set(mainstream_domains or [])
        self.niche = set(niche_domains or [])
        self.mainstream_penalty = mainstream_penalty
        self.niche_boost = niche_boost
        self.half_life = half_life_hours
        self.cluster_threshold = cluster_threshold
        self._patterns = {
            t.name: [(term, w, _term_regex(term)) for term, w in t.keywords.items()]
            for t in topics
        }
        self._excludes = {t.name: [_term_regex(e) for e in t.exclude] for t in topics}

    # ------------------------------------------------------------------ relevance
    def relevance(self, a: Article) -> tuple[float, list[str], list[str]]:
        best = 0.0
        topics: list[str] = []
        terms: set[str] = set()
        for t in self.topics:
            text = f"{a.title} {a.summary}"
            if any(p.search(text) for p in self._excludes[t.name]):
                continue
            s = 0.0
            hit_terms = []
            for term, w, pat in self._patterns[t.name]:
                if pat.search(a.title):
                    s += 2 * w
                    hit_terms.append(term)
                elif pat.search(a.summary):
                    s += w
                    hit_terms.append(term)
            # Several distinct terms matching is a much stronger signal than one.
            if len(hit_terms) > 1:
                s *= 1 + 0.25 * (len(hit_terms) - 1)
            if s >= t.min_score:
                topics.append(t.name)
                terms.update(hit_terms)
                best = max(best, s)
        return best, topics, sorted(terms)

    # ------------------------------------------------------------------ other factors
    def _domain_factor(self, domain: str) -> float:
        def matches(pool: set[str]) -> bool:
            return any(domain == d or domain.endswith("." + d) for d in pool)

        if matches(self.niche):
            return self.niche_boost
        if matches(self.mainstream):
            return self.mainstream_penalty
        return 1.0

    def _recency(self, a: Article, now: datetime) -> float:
        if not a.published:
            return 0.7
        age_h = max(0.0, (now - a.published).total_seconds() / 3600)
        return 0.5 ** (age_h / self.half_life)

    # ------------------------------------------------------------------ clustering
    @staticmethod
    def _tokens(title: str) -> set[str]:
        return {w for w in _WORD.findall(title.lower()) if w not in _STOP and len(w) > 2}

    def cluster(self, articles: list[Article]) -> list[list[Article]]:
        """Group articles about the same story (same URL or very similar titles)."""
        clusters: list[tuple[set[str], set[str], list[Article]]] = []
        for a in articles:
            toks = self._tokens(a.title)
            for keys, ctoks, members in clusters:
                same_url = a.key in keys
                jac = len(toks & ctoks) / len(toks | ctoks) if toks and ctoks else 0.0
                if same_url or jac >= self.cluster_threshold:
                    members.append(a)
                    keys.add(a.key)
                    ctoks |= toks
                    break
            else:
                clusters.append(({a.key}, set(toks), [a]))
        return [m for _, _, m in clusters]

    # ------------------------------------------------------------------ main entry
    def rank(self, articles: list[Article], now: datetime | None = None) -> list[Article]:
        now = now or datetime.now(timezone.utc)

        relevant: list[Article] = []
        for a in articles:
            rel, topics, terms = self.relevance(a)
            if topics:
                a.score, a.matched_topics, a.matched_terms = rel, topics, terms
                relevant.append(a)

        results: list[Article] = []
        for group in self.cluster(relevant):
            domains = {g.publisher_domain for g in group if g.publisher_domain}
            origins = {g.origin.split(":")[0] for g in group}
            # Representative = most niche, most relevant, most engaged.
            lead = max(
                group,
                key=lambda g: (g.score * self._domain_factor(g.publisher_domain), g.engagement),
            )
            engagement = sum(g.engagement for g in group)
            corroboration = 1 + 0.5 * (max(len(domains), len(origins)) - 1)
            score = (
                max(g.score for g in group)
                * (1 + 0.3 * math.log1p(engagement))
                * min(corroboration, 3.0)
                * self._domain_factor(lead.publisher_domain)
                * self._recency(lead, now)
            )
            lead.score = round(score, 3)
            lead.matched_topics = sorted({t for g in group for t in g.matched_topics})
            lead.matched_terms = sorted({t for g in group for t in g.matched_terms})
            lead.engagement = engagement
            lead.also_reported_by = sorted(domains - {lead.publisher_domain})
            results.append(lead)

        results.sort(key=lambda a: a.score, reverse=True)
        return results
