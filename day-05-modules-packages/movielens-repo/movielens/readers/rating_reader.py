import csv
from pathlib import Path

from movielens.datasets.rating_dataset import RatingDataset
from movielens.models import Rating


class RatingReader:
    @staticmethod
    def read(csv_path):
        ratings = []
        with Path(csv_path).open("r", encoding="utf-8", newline="") as file:
            for row in csv.DictReader(file):
                ratings.append(
                    Rating(
                        user_id=int(row["userId"]),
                        movie_id=int(row["movieId"]),
                        rating=float(row["rating"]),
                        timestamp=int(row["timestamp"]),
                    )
                )
        return RatingDataset(ratings)
