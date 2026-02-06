# Python conversion (from Java)

This folder contains a direct Python translation of the Java "library system" project found in the input zip.

## How to run

From this folder:

```bash
python -m library_system.main
```

You'll see the available commands (same as the Java version). Example:

```text
addUser John Doe, Cairo, 01000000000
addBook Clean Code, Robert C. Martin, 9780132350884
borrowDoc 0, 0
printLoans
exit
```

## Notes

- The code aims to preserve the original behavior and command interface.
- Java's `equals()` methods were translated to Python `__eq__`.
- Collections/Maps were translated to Python `list`/`dict`.
