# Python Inventory Manager

A modular command-line inventory management application built in Python using object-oriented design patterns, SQLite database persistence, strict type hinting, and automated unit testing.

## Features

- **Polymorphic Item Hierarchy (`items.py`):** Uses an Abstract Base Class (`Item`) with concrete subclasses (`ElectronicItem`, `PerishableItem`, `ClothingItem`) that implement custom detail formatting while sharing total value and summary calculations.
- **Factory Creation Pattern (`itemfactory.py`):** Encapsulates item instantiation and user prompts per item category, keeping menu routing decoupled from object construction.
- **Repository / DAO Storage with SQLite (`inventory.py`):** Persists inventory records in a local SQLite database (`inventory.db`) using parameterized queries, Single Table Inheritance, zero-padded 3-digit display IDs (`001`–`999`), ID normalization, and total inventory valuation.
- **Interactive CLI (`main.py`):** Uses structural pattern matching (`match` / `case`) and EAFP exception handling (`try` / `except`) for resilient menu navigation.
- **Automated Unit Testing (`test_inventory.py`):** Covers CRUD persistence, subclass reconstruction, total valuation, and invalid/missing ID error handling using Python's built-in `unittest` framework and isolated temporary databases.

## Project Structure

```text
PythonInventoryManager/
├── main.py              # CLI menu loop and user interaction routing
├── items.py             # Abstract Item base class and concrete item subclasses
├── itemfactory.py       # Factory class for constructing item subclasses
├── inventory.py         # SQLite-backed repository managing persistence, IDs, and queries
├── test_inventory.py    # Automated unittest suite for repository CRUD and edge cases
└── .gitignore           # Excludes local virtual environment, IDE files, and .db files
