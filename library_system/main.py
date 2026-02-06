from __future__ import annotations
import sys

from .library import Library
from .user import User
from .internal_user import InternalUser
from .book import Book
from .technical_report import TechnicalReport
from .journal import Journal

lib = Library()

def print_header() -> None:
    print("COMMANDS:")
    print("addUser name, address, phone")
    print("addIntUser name, address, phone, id")
    print("rmUser userId")
    print("addBook title, authors, ISBN")
    print("addReport title, ref, authors")
    print("addJournal title")
    print("rmDoc docId")
    print("borrowDoc userId, docId")
    print("returnDoc docId")
    print("searchUser name")
    print("searchDoc title")
    print("isHolding userId, docId")
    print("printLoans")
    print("printUser userId")
    print("printDoc docId")
    print("exit")

def get_args(cmd: str) -> list[str]:
    s = cmd.strip()
    if " " not in s:
        return []
    s = s[s.index(" "):].strip()
    return [a.strip() for a in s.split(",") if a.strip() != ""]

def add_user(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 3:
        return
    user = User(args[0], args[1], args[2])
    lib.add_user(user)
    print(f"Added user: {user.get_code()} - {user.get_name()}")

def add_int_user(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 4:
        return
    user = InternalUser(args[0], args[1], args[2], args[3])
    lib.add_user(user)
    print(f"Added user: {user.get_code()} - {user.get_name()}")

def rm_user(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 1:
        return
    try:
        user_id = int(args[0])
    except ValueError:
        return
    user = lib.get_user(user_id)
    if lib.remove_user(user_id) and user is not None:
        print(f"Removed user: {user.get_code()} - {user.get_name()}")

def add_book(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 3:
        return
    doc = Book(args[0], args[1], args[2])
    lib.add_document(doc)
    print(f"Added doc: {doc.get_code()} - {doc.get_title()}")

def add_report(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 3:
        return
    doc = TechnicalReport(args[0], args[1], args[2])
    lib.add_document(doc)
    print(f"Added doc: {doc.get_code()} - {doc.get_title()}")

def add_journal(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 1:
        return
    doc = Journal(args[0])
    lib.add_document(doc)
    print(f"Added doc: {doc.get_code()} - {doc.get_title()}")

def rm_doc(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 1:
        return
    try:
        doc_id = int(args[0])
    except ValueError:
        return
    doc = lib.get_document(doc_id)
    if lib.remove_document(doc_id) and doc is not None:
        print(f"Removed doc: {doc.get_code()} - {doc.get_title()}")

def borrow_doc(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 2:
        return
    try:
        user_id = int(args[0]); doc_id = int(args[1])
    except ValueError:
        return
    user = lib.get_user(user_id)
    doc = lib.get_document(doc_id)
    if user is None or doc is None:
        return
    if lib.borrow_document(user, doc):
        print(f"New loan: {user.get_name()} - {doc.get_title()}")

def return_doc(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 1:
        return
    try:
        doc_id = int(args[0])
    except ValueError:
        return
    doc = lib.get_document(doc_id)
    if doc is None:
        return
    user = doc.get_borrower()
    if user is None:
        return
    if lib.return_document(doc):
        print(f"Loan closed: {user.get_name()} - {doc.get_title()}")

def search_user(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 1:
        return
    for user in lib.search_user(args[0]):
        print(f"User found: {user.get_code()} - {user.get_name()}")

def search_doc(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 1:
        return
    for doc in lib.search_document_by_title(args[0]):
        print(f"Doc found: {doc.get_code()} - {doc.get_title()}")

def is_holding(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 2:
        return
    try:
        user_id = int(args[0]); doc_id = int(args[1])
    except ValueError:
        return
    user = lib.get_user(user_id)
    doc = lib.get_document(doc_id)
    if user is None or doc is None:
        return
    if lib.is_holding(user, doc):
        print(f"{user.get_name()} is holding {doc.get_title()}")
    else:
        print(f"{user.get_name()} is not holding {doc.get_title()}")

def print_user(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 1:
        return
    try:
        user_id = int(args[0])
    except ValueError:
        return
    user = lib.get_user(user_id)
    if user is not None:
        user.print_info()

def print_doc(cmd: str) -> None:
    args = get_args(cmd)
    if len(args) < 1:
        return
    try:
        doc_id = int(args[0])
    except ValueError:
        return
    doc = lib.get_document(doc_id)
    if doc is not None:
        doc.print_info()

def dispatch_command(cmd: str) -> None:
    if cmd.startswith("addUser"):
        add_user(cmd)
    if cmd.startswith("addIntUser"):
        add_int_user(cmd)
    if cmd.startswith("rmUser"):
        rm_user(cmd)
    if cmd.startswith("addBook"):
        add_book(cmd)
    if cmd.startswith("addReport"):
        add_report(cmd)
    if cmd.startswith("addJournal"):
        add_journal(cmd)
    if cmd.startswith("rmDoc"):
        rm_doc(cmd)
    if cmd.startswith("borrowDoc"):
        borrow_doc(cmd)
    if cmd.startswith("returnDoc"):
        return_doc(cmd)
    if cmd.startswith("searchUser"):
        search_user(cmd)
    if cmd.startswith("searchDoc"):
        search_doc(cmd)
    if cmd.startswith("isHolding"):
        is_holding(cmd)
    if cmd.startswith("printLoans"):
        lib.print_all_loans()
    if cmd.startswith("printUser"):
        print_user(cmd)
    if cmd.startswith("printDoc"):
        print_doc(cmd)

def main() -> None:
    print_header()
    s = ""
    while s != "exit":
        try:
            s = input()
        except EOFError:
            break
        dispatch_command(s)

if __name__ == "__main__":
    main()
