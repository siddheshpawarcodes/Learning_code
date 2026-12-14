"""Pydantic schemas: what the API accepts and returns. Note that password_hash is in NO output schema."""
from typing import Annotated, List, Literal, Optional

from pydantic import BaseModel, ConfigDict, Field, StringConstraints

Status = Literal["want", "reading", "done"]

# Stripped BEFORE the checks run, so a stray space from copy-and-paste is forgiven. Passwords are
# never stripped: leading or trailing spaces can be part of a real password.
Email = Annotated[str, StringConstraints(strip_whitespace=True, max_length=255,
                                         pattern=r"^[^@\s]+@[^@\s]+\.[^@\s]+$")]
LoginEmail = Annotated[str, StringConstraints(strip_whitespace=True, max_length=255)]


class RegisterIn(BaseModel):
    email: Email
    password: str = Field(min_length=8, max_length=128)


class LoginIn(BaseModel):
    email: LoginEmail
    password: str = Field(max_length=128)


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)  # allow building this from an ORM object
    id: int
    email: str
    is_admin: bool


class BookIn(BaseModel):
    title: str = Field(min_length=1, max_length=200)
    author: str = Field(min_length=1, max_length=200)
    pages: Optional[int] = Field(default=None, ge=1, le=10000)


class BookUpdate(BaseModel):
    """Only these fields can ever be changed through the API (protects against mass assignment)."""
    title: Optional[str] = Field(default=None, min_length=1, max_length=200)
    author: Optional[str] = Field(default=None, min_length=1, max_length=200)
    pages: Optional[int] = Field(default=None, ge=1, le=10000)
    status: Optional[Status] = None
    rating: Optional[int] = Field(default=None, ge=1, le=5)


class BookOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    author: str
    pages: Optional[int]
    status: str
    rating: Optional[int]


class BookPage(BaseModel):
    items: List[BookOut]
    total: int  # how many match in total, so a client can build "page 2 of 7"
    limit: int
    offset: int
