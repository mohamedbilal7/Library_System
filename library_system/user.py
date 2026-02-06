from __future__ import annotations
from typing import List, TYPE_CHECKING

if TYPE_CHECKING:
    from .loan import Loan

class User:
    """Represents a library user."""

    next_user_code_available: int = 0

    def __init__(self, name: str, addr: str, phone: str):
        self.user_code: int = User.next_user_code_available
        User.next_user_code_available += 1

        self.full_name: str = name
        self.address: str = addr
        self.phone_number: str = phone
        self.loans: List["Loan"] = []

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, User):
            return NotImplemented
        return self.user_code == other.user_code

    def authorized_user(self) -> bool:
        return False

    def get_code(self) -> int:
        return self.user_code

    def get_name(self) -> str:
        return self.full_name

    def get_address(self) -> str:
        return self.address

    def get_phone(self) -> str:
        return self.phone_number

    def add_loan(self, loan: "Loan") -> None:
        self.loans.append(loan)

    def number_of_loans(self) -> int:
        return len(self.loans)

    def remove_loan(self, loan: "Loan") -> None:
        # match Java's Collection.remove semantics (remove first matching element)
        try:
            self.loans.remove(loan)
        except ValueError:
            pass

    def print_info(self) -> None:
        print(f"User: {self.get_code()} - {self.get_name()}")
        print(f"Address: {self.get_address()}")
        print(f"Phone: {self.get_phone()}")
        print("Borrowed documents:")
        for loan in list(self.loans):
            doc = loan.get_document()
            print(f"{doc.get_code()} - {doc.get_title()}")
