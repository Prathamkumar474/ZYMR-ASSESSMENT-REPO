from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app.db import Base
from app.services.movie_service import MovieService
from app.schemas import MovieCreate

def get_test_db():
    engine = create_engine("sqlite:///:memory:", connect_args={"check_same_thread": False})
    TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
    Base.metadata.create_all(bind=engine)
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()

def test_create_and_get_movie():
    db = next(get_test_db())
    svc = MovieService(db)
    created = svc.create(MovieCreate(title="Inception", director="Nolan", releaseYear=2010, genre="Sci-Fi", rating=9))
    fetched = svc.get(created.id)
    assert fetched.title == "Inception"
    assert fetched.rating == 9