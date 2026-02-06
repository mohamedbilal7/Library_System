from __future__ import annotations
from dataclasses import dataclass
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from .user import User
    from .document import Document

@dataclass(eq=False)
class Loan:
    user: "User"
    document: "Document"

    def get_user(self) -> "User":
        return self.user

    def get_document(self) -> "Document":
        return self.document

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Loan):
            return NotImplemented
        return self.user == other.user and self.document == other.document

    def print(self) -> None:
        print(
            f"User: {self.user.get_code()} - {self.user.get_name()} "
            f"holds doc: {self.document.get_code()} - {self.document.get_title()}"
        )
