from __future__ import annotations
from .document import Document

class Book(Document):
    def __init__(self, tit: str, auth: str, isbn: str):
        super().__init__(tit)
        self.isbn_code = isbn
        self.authors = auth

    def print_info(self) -> None:
        self._print_header()
        self._print_authors()
        self._print_general_info()
        self._print_availability()
