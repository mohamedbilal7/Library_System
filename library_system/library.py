from __future__ import annotations
from typing import Dict, List, Optional

from .document import Document
from .loan import Loan
from .user import User

class Library:
    def __init__(self):
        self.documents: Dict[int, Document] = {}
        self.users: Dict[int, User] = {}
        self.loans: List[Loan] = []
        self.MAX_NUMBER_OF_LOANS: int = 20

    def add_user(self, user: User) -> bool:
        if user not in self.users.values():
            self.users[user.get_code()] = user
            return True
        return False

    def remove_user(self, user_code: int) -> bool:
        user = self.users.get(user_code)
        if user is None or user.number_of_loans() > 0:
            return False
        self.users.pop(user_code, None)
        return True

    def get_user(self, user_code: int) -> Optional[User]:
        return self.users.get(user_code)

    def add_document(self, doc: Document) -> bool:
        if doc not in self.documents.values():
            self.documents[doc.get_code()] = doc
            return True
        return False

    def remove_document(self, doc_code: int) -> bool:
        doc = self.documents.get(doc_code)
        if doc is None or doc.is_out():
            return False
        self.documents.pop(doc_code, None)
        return True

    def get_document(self, doc_code: int) -> Optional[Document]:
        return self.documents.get(doc_code)

    def _add_loan(self, loan: Optional[Loan]) -> None:
        if loan is None:
            return
        user = loan.get_user()
        doc = loan.get_document()
        self.loans.append(loan)
        user.add_loan(loan)
        doc.add_loan(loan)

    def _remove_loan(self, loan: Optional[Loan]) -> None:
        if loan is None:
            return
        user = loan.get_user()
        doc = loan.get_document()
        try:
            self.loans.remove(loan)
        except ValueError:
            pass
        user.remove_loan(loan)
        doc.remove_loan()

    def borrow_document(self, user: Optional[User], doc: Optional[Document]) -> bool:
        if user is None or doc is None:
            return False
        if (
            user.number_of_loans() < self.MAX_NUMBER_OF_LOANS
            and doc.is_available()
            and doc.authorized_loan(user)
        ):
            loan = Loan(user, doc)
            self._add_loan(loan)
            return True
        return False

    def return_document(self, doc: Optional[Document]) -> bool:
        if doc is None:
            return False
        if doc.is_out():
            user = doc.get_borrower()
            loan = Loan(user, doc)  # equality-based lookup, like Java
            self._remove_loan(loan)
            return True
        return False

    def is_holding(self, user: Optional[User], doc: Optional[Document]) -> bool:
        if user is None or doc is None:
            return False
        return Loan(user, doc) in self.loans

    def search_user(self, name: str) -> List[User]:
        return [u for u in self.users.values() if name in u.get_name()]

    def search_document_by_title(self, title: str) -> List[Document]:
        return [d for d in self.documents.values() if title in d.get_title()]

    def search_document_by_authors(self, authors: str) -> List[Document]:
        return [d for d in self.documents.values() if authors in d.get_authors()]

    def search_document_by_isbn(self, isbn: str) -> int:
        for d in self.documents.values():
            if isbn == d.get_isbn():
                return d.get_code()
        return -1

    def print_all_loans(self) -> None:
        for loan in list(self.loans):
            loan.print()

    def print_user_info(self, user: User) -> None:
        user.print_info()

    def print_document_info(self, doc: Document) -> None:
        doc.print_info()
