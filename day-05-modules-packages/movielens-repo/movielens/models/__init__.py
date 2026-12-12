"""Domain models exposed at the movielens.models package level."""

from .movie import Movie
from .rating import Rating

__all__ = ["Movie", "Rating"]
