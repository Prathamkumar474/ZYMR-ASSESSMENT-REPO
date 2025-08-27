from typing import Optional, Annotated
from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime

CurrentYear = datetime.now().year
Rating = Annotated[int, Field(ge=1, le=10)]
Year   = Annotated[int, Field(ge=1888, le=CurrentYear + 1)]

class MovieBase(BaseModel):
    title: str = Field(..., min_length=1)
    director: Optional[str] = None
    releaseYear: Optional[Year] = None
    genre: Optional[str] = None
    rating: Optional[Rating] = None

class MovieCreate(MovieBase):
    pass

class MovieUpdate(MovieBase):
    pass

class MovieOut(MovieBase):
    id: str
    model_config = ConfigDict(from_attributes=True) 
