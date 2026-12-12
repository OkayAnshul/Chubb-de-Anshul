from movielens.models import Rating


class RatingDataset:
    def __init__(self, ratings=None):
        self.ratings = ratings or []

    def __len__(self):
        return len(self.ratings)

    def __iter__(self):
        return iter(self.ratings)

    def find_by_movie(self, movie_id):
        return [rating for rating in self.ratings if rating.movie_id == movie_id]

    def average_for_movie(self, movie_id):
        values = [rating.rating for rating in self.find_by_movie(movie_id)]
        return sum(values) / len(values) if values else None
