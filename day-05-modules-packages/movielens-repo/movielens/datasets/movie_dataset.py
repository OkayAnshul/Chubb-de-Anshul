from movielens.models import Movie


class MovieDataset:
    def __init__(self, movies=None):
        self.movies = movies or []
        self._movies_by_id = {movie.movie_id: movie for movie in self.movies}

    def __len__(self):
        return len(self.movies)

    def __iter__(self):
        return iter(self.movies)

    def find_movie(self, movie_id):
        return self._movies_by_id.get(movie_id)

    def find_movie_by_title(self, title):
        search_text = title.casefold()
        return [movie for movie in self.movies if search_text in movie.title.casefold()]
