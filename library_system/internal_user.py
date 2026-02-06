from __future__ import annotations
from .user import User

class InternalUser(User):
    def __init__(self, name: str, addr: str, phone: str, id_: str):
        super().__init__(name, addr, phone)
        self.internal_id: str = id_

    def authorized_user(self) -> bool:
        return True
