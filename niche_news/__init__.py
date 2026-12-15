"""Niche news scanner: find high-signal stories on the topics you care about."""
from .models import Article
from .ranker import Ranker, Topic

__all__ = ["Article", "Ranker", "Topic"]
