class Movie:
    def __init__(self, movie_id, title, genres):
        self.movie_id = movie_id
        self.title = title
        self.genres = genres

    def __repr__(self):
        return (
            f"Movie(movie_id={self.movie_id}, "
            f"title={self.title!r}, genres={self.genres!r})"
        )
