from datetime import datetime, timezone

try:
    from dateutil import tz
except ImportError:
    tz = None


class Rating:
    def __init__(self, user_id, movie_id, rating, timestamp):
        self.user_id = user_id
        self.movie_id = movie_id
        self.rating = rating
        self.timestamp = timestamp

    @property
    def rated_at(self):
        return datetime.fromtimestamp(
            self.timestamp,
            tz=(tz.UTC if tz is not None else timezone.utc),
        )

    def __repr__(self):
        return (
            f"Rating(user_id={self.user_id}, movie_id={self.movie_id}, "
            f"rating={self.rating}, timestamp={self.timestamp})"
        )
