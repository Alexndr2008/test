from __future__ import annotations
from pydantic import BaseModel
from core.models.books import Book
from typing import Optional, Sequence


class BookCreateDTO(BaseModel):
    title: str
    description: str
    author: str


class BookUpdateDTO(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    author: Optional[str] = None


class BookResponseDTO(BaseModel):
    id: str
    title: str
    description: str
    author: str


class BookListReposnseDTO(BaseModel):
    Sequence[Book]