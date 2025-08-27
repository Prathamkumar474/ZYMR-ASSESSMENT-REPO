
import uuid
from sqlalchemy import Column, Integer, String, CheckConstraint
from app.db import Base

class Movie(Base):
    __tablename__ = "movies"
    id = Column(String, primary_key=True, default=lambda: str(uuid.uuid4()))
    title = Column(String, nullable=False, index=True)
    director = Column(String, index=True)
    releaseYear = Column(Integer)   # e.g., 1994
    genre = Column(String)
    rating = Column(Integer)        # 1..10
    __table_args__ = (CheckConstraint("rating BETWEEN 1 AND 10", name="ck_movies_rating_1_10"),)
