from __future__ import annotations
from .document import Document
from .user import User

class Journal(Document):
    def __init__(self, tit: str):
        super().__init__(tit)

    def authorized_loan(self, user: User) -> bool:
        return user.authorized_user()
