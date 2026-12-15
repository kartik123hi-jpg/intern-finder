# Niche News Scanner

Automatically scans the web for **niche, high-signal news** on the topics you care
about, and writes a ranked digest (Markdown or JSON).

## How it finds "niche key" news

1. **Collects** candidates from:
   - Google News search (RSS) for your queries
   - Hacker News (Algolia API), with points and comments
   - Reddit search, optionally limited to specific subreddits
   - Any RSS/Atom feeds you list (blogs, journals, trade press)
2. **Filters** for relevance using weighted keywords per topic. A match in the title
   counts double, several different keywords matching boosts the score, and exclude
   terms drop an article entirely.
3. **Clusters** duplicate coverage of the same story (same URL or similar titles).
4. **Scores** each story:

   | Factor | Why |
   |---|---|
   | Relevance | How strongly it matches your topic keywords |
   | Engagement | HN points and Reddit upvotes/comments (log-scaled) |
   | Corroboration | Reported by several independent domains means it's *key* |
   | Niche factor | Boosts specialist outlets, damps mainstream ones |
   | Recency | Exponential decay (configurable half-life) |

5. **Remembers** what it already showed you (SQLite), so each run only shows new stories.

## Usage

```bash
pip install -r requirements.txt
cp config.example.yaml config.yaml      # then edit topics, feeds and domains

python -m niche_news                     # print digest to the terminal
python -m niche_news -o digest.md        # write to a file
python -m niche_news --format json -o digest.json
python -m niche_news --watch 60          # rescan every 60 minutes
python -m niche_news --no-memory -v      # ignore history, verbose logging
```

To run it daily with cron:

```
0 7 * * * cd /path/to/repo && python -m niche_news -o digests/$(date +\%F).md
```

## Tuning tips

- **Too much noise?** Raise a topic's `min_score`, add `exclude` terms, or raise
  `ranking.min_final_score`.
- **Too mainstream?** Add domains to `mainstream_domains` or lower `mainstream_penalty`.
- **Missing a niche?** Add its specialist blogs and newsletters as RSS feeds and to
  `niche_domains`.
- Use multi-word keywords (`"logical qubits"`) for precision. Single words widen recall.

## Tests

```bash
python -m pytest -q
```

The tests run offline against sample feeds.
