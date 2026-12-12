import sys
from pathlib import Path

# Support direct execution: python movielens/__main__.py
if __package__ is None or __package__ == "":
    package_parent = Path(__file__).resolve().parent.parent
    sys.path.insert(0, str(package_parent))

from movielens.readers.movie_reader import MovieReader
from movielens.readers.rating_reader import RatingReader
from movielens.writers.json_writer import JsonWriter
from movielens.config import DATA_ROOT, OUTPUT_ROOT


def main():
    movies = MovieReader.read(DATA_ROOT / "movies.csv")
    ratings = RatingReader.read(DATA_ROOT / "ratings.csv")

    print(f"Loaded {len(movies):,} movies")
    print(f"Loaded {len(ratings):,} ratings")

    toy_story = movies.find_movie(1)
    print("Movie 1:", toy_story)
    print("Title search:", movies.find_movie_by_title("Toy Story")[:3])
    print("Movie 1 average rating:", ratings.average_for_movie(1))

    movies_path = JsonWriter.write_movies(movies, OUTPUT_ROOT / "movies.json")
    ratings_path = JsonWriter.write_ratings(ratings, OUTPUT_ROOT / "ratings.json")
    print("Wrote:", movies_path)
    print("Wrote:", ratings_path)


if __name__ == "__main__":
    main()
