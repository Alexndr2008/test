from abc import abstractmethod, ABC
from core.models.books import Book
from typing import Sequence


class BookRepository(ABC):

    @abstractmethod
    def list(self) -> Sequence[Book]: ...


    @abstractmethod
    def create(self, title: str, description: str, auhtor: str) -> Book: ...


    @abstractmethod
    def get_by_id(self, id: str, title: str, description: str, author: str) -> Book | None: ...


    @abstractmethod
    def delete(self, id: str) -> None: ...