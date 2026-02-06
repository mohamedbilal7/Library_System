from __future__ import annotations
from .document import Document
from .user import User

class TechnicalReport(Document):
    def __init__(self, tit: str, ref: str, auth: str):
        super().__init__(tit)
        self.ref_no: str = ref
        self.authors = auth

    def authorized_loan(self, user: User) -> bool:
        return False

    def get_ref_no(self) -> str:
        return self.ref_no

    def _print_ref_no(self) -> None:
        print(f"Ref. No.: {self.get_ref_no()}")

    def print_info(self) -> None:
        self._print_header()
        self._print_authors()
        self._print_general_info()
        self._print_ref_no()
        self._print_availability()
