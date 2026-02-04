from domain.repositories.books_repositories import BookRepository
from core.models.books import Book
from core.database import database
from typing import Sequence
from uuid import uuid4


class InMamoryBookRepository(BookRepository):

    def create(self, title: str, description: str, author: str) -> Book:
        book_id = str(uuid4())
        book_data = {
            'id': book_id,
            'title': title,
            'description': description,
            'author': author
        }

        database.books[book_id] = book_id
        return Book(
            id=book_id,
            title=title,
            description=description,
            author=author
        )
    
    def list(self):
        return [Book(**book) for book in database.books.values() ]
    

    def get_by_id(self, id: str) -> Book| None:
        book = database.books.get(id)
        if not book:
            return None
        return Book(
            id=book['id'],
            title=book['title'],
            description=book['description'],
            author=['author']
        )
    

    def update(self, id: str, title: str, description: str, auhtor: str) -> Book:
        book = database.books.get(id)
        if not book:
            return None
        
        if title:
            book['title'] = title
        if description:
            book['description'] = description
        if auhtor: 
            book['author'] = auhtor
        return Book(**book)
    

    def delete(self, id: str) -> None:
        if not database.books.get(id):
            return 404
        database.books.pop(id, None)
        return None