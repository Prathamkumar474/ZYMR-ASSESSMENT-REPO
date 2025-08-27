from typing import Optional
from sqlalchemy.orm import Session
from app.dao.movie_dao import MovieDAO
from app import schemas
from app.models import Movie

class MovieService:
    def __init__(self, db: Session):
        self.dao = MovieDAO(db)

    def list(self, limit: int, offset: int):
        return self.dao.list(limit, offset)

    def get(self, movie_id: str) -> Optional[Movie]:
        return self.dao.get(movie_id)

    def create(self, payload: schemas.MovieCreate) -> Movie:
        return self.dao.create(payload.model_dump(exclude_unset=True))

    def update(self, movie_id: str, payload: schemas.MovieUpdate) -> Optional[Movie]:
        movie = self.dao.get(movie_id)
        if not movie:
            return None
        return self.dao.update(movie, payload.model_dump(exclude_unset=True))

    def delete(self, movie_id: str) -> bool:
        movie = self.dao.get(movie_id)
        if not movie:
            return False
        self.dao.delete(movie)
        return True
