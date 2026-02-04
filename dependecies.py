from infrastructure.repositories.book_repositories_impl import InMamoryBookRepository


def get_book_repository():
    return InMamoryBookRepository()