from typing import List
from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy.orm import Session
from app import schemas
from app.services.movie_service import MovieService
from app.db import get_db

router = APIRouter()

@router.get("/", response_model=List[schemas.MovieOut])
def list_movies(db: Session = Depends(get_db),
                limit: int = Query(10, ge=1, le=100),
                offset: int = Query(0, ge=0)):
    return MovieService(db).list(limit=limit, offset=offset)

@router.get("/{movie_id}", response_model=schemas.MovieOut)
def get_movie(movie_id: str, db: Session = Depends(get_db)):
    movie = MovieService(db).get(movie_id)
    if not movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
    return movie

@router.post("/", response_model=schemas.MovieOut, status_code=status.HTTP_201_CREATED)
def create_movie(payload: schemas.MovieCreate, db: Session = Depends(get_db)):
    return MovieService(db).create(payload)

@router.put("/{movie_id}", response_model=schemas.MovieOut)
def update_movie(movie_id: str, payload: schemas.MovieUpdate, db: Session = Depends(get_db)):
    movie = MovieService(db).update(movie_id, payload)
    if not movie:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
    return movie

@router.delete("/{movie_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_movie(movie_id: str, db: Session = Depends(get_db)):
    ok = MovieService(db).delete(movie_id)
    if not ok:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Movie not found")
    return None
