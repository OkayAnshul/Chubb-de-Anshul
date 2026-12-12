from pathlib import Path

try:
    import simplejson as json
except ImportError:
    import json

from movielens.datasets.movie_dataset import MovieDataset
from movielens.datasets.rating_dataset import RatingDataset


class JsonWriter:
    @staticmethod
    def write_movies(dataset, output_path):
        return JsonWriter._write(dataset.movies, output_path)

    @staticmethod
    def write_ratings(dataset, output_path):
        return JsonWriter._write(dataset.ratings, output_path)

    @staticmethod
    def _write(items, output_path):
        path = Path(output_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open("w", encoding="utf-8") as file:
            json.dump([item.__dict__ for item in items], file, indent=2)
        return path
