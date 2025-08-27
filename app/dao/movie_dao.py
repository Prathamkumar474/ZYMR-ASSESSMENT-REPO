from sqlalchemy.orm import Session
from app.models import Movie

class MovieDAO:
    def __init__(self, db: Session):
        self.db = db

    def list(self, limit: int, offset: int):
        return self.db.query(Movie).offset(offset).limit(limit).all()

    def get(self, movie_id: str):
        # OLD: return self.db.query(Movie).get(movie_id)
        return self.db.get(Movie, movie_id)   # ✅ modern API

    def create(self, data: dict):
        movie = Movie(**data)
        self.db.add(movie)
        self.db.commit()
        self.db.refresh(movie)
        return movie

    def update(self, movie: Movie, data: dict):
        for k, v in data.items():
            setattr(movie, k, v)
        self.db.commit()
        self.db.refresh(movie)
        return movie

    def delete(self, movie: Movie):
        self.db.delete(movie)
        self.db.commit()
