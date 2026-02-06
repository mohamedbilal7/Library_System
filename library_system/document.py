from __future__ import annotations
from dataclasses import dataclass, field
from typing import Optional, TYPE_CHECKING

if TYPE_CHECKING:
    from .loan import Loan
    from .user import User

class Document:
    """Base class for documents in the library system.

    This is a direct, idiomatic Python translation of the original Java code.
    """

    next_document_code_available: int = 0

    def __init__(self, tit: str):
        self.document_code: int = Document.next_document_code_available
        Document.next_document_code_available += 1

        self.title: str = tit
        self.authors: str = ""
        self.isbn_code: str = ""
        self.loan: Optional["Loan"] = None

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Document):
            return NotImplemented
        return self.document_code == other.document_code

    def is_available(self) -> bool:
        return self.loan is None

    def is_out(self) -> bool:
        return not self.is_available()

    def authorized_loan(self, user: "User") -> bool:
        return True

    def get_borrower(self) -> Optional["User"]:
        return self.loan.get_user() if self.loan is not None else None

    def get_code(self) -> int:
        return self.document_code

    def get_title(self) -> str:
        return self.title

    def get_authors(self) -> str:
        return self.authors

    def get_isbn(self) -> str:
        return self.isbn_code

    def add_loan(self, ln: "Loan") -> None:
        self.loan = ln

    def remove_loan(self) -> None:
        self.loan = None

    # --- printing helpers (kept close to Java version) ---
    def _print_authors(self) -> None:
        print(f"Author(s): {self.get_authors()}")

    def _print_header(self) -> None:
        print(f"Document: {self.get_code()} - {self.get_title()}")

    def _print_availability(self) -> None:
        if self.loan is None:
            print("Available.")
        else:
            user = self.loan.get_user()
            print(f"Hold by {user.get_code()} - {user.get_name()}")

    def _print_general_info(self) -> None:
        print(f"Title: {self.get_title()}")
        if self.get_isbn() != "":
            print(f"ISBN: {self.get_isbn()}")

    def print_info(self) -> None:
        self._print_header()
        self._print_general_info()
        self._print_availability()
