from fastapi import (
    APIRouter, status, Depends, HTTPException
)
from domain.repositories.books_repositories import BookRepository
from application.dto.books import (
    BookCreateDTO,
    BookListReposnseDTO,
    BookResponseDTO,
    BookUpdateDTO
)
from dependecies import get_book_repository

book_router = APIRouter(
    prefix='/books', tags=['Ишак позорный']
)


@book_router.post('/', response_model=BookResponseDTO, status_code=201)
def create_book(request: BookCreateDTO, repo: BookRepository = Depends(get_book_repository)):
    response = repo.create(
        title=request.title,
        description=request.description,
        author=request.author
    )
    return response


@book_router.get('/', response_model=list[BookResponseDTO])
def list_books(repo: BookRepository = Depends(get_book_repository)):
    return repo.list()


@book_router.get('/{id}', response_model=BookResponseDTO)
def get_book(id: str, repo: BookRepository = Depends(get_book_repository)):
    book = repo.get_by_id(id=id)
    if not book:
        raise HTTPException(404, 'BOOK NOT FOUND')
    return book


@book_router.patch('/{id}', response_model=BookResponseDTO)
def update_book(id: str, request: BookUpdateDTO, repo: BookRepository = Depends(get_book_repository)):
    book = repo.update(
        id=id,
        title=request.title,
        description=request.description,
        author=request.author
    )
    if not book:
        raise HTTPException(404, 'BOOK NOT FOUND')
    return book



@book_router.delete('/{id}', status_code=204)
def delete_book(id: str, repo: BookRepository = Depends(get_book_repository)):
    repo.delete(id=id)