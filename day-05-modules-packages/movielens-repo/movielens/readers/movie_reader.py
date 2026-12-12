import csv
from pathlib import Path

from movielens.datasets.movie_dataset import MovieDataset
from movielens.models import Movie


class MovieReader:
    @staticmethod
    def read(csv_path):
        movies = []
        with Path(csv_path).open("r", encoding="utf-8", newline="") as file:
            for row in csv.DictReader(file):
                genres = tuple(row["genres"].split("|"))
                movies.append(Movie(int(row["movieId"]), row["title"], genres))
        return MovieDataset(movies)
