# Python Inventory Manager

A modular command-line inventory management application built in Python using object-oriented design patterns, strict type hinting, and input validation.

## Features

* **Polymorphic Item Hierarchy (`items.py`):** Uses an Abstract Base Class (`Item`) with concrete subclasses (`ElectronicItem`, `PerishableItem`, `ClothingItem`) that implement custom detail formatting while sharing total value and summary calculations.
* **Factory Creation Pattern (`itemfactory.py`):** Encapsulates item instantiation and user prompts per item category, keeping menu routing decoupled from object construction.
* **Repository / DAO Storage (`inventory.py`):** Manages items in memory with auto-incrementing, zero-padded 3-digit IDs (`001`–`999`), ID normalization, case-insensitive name search, and total inventory valuation.
* **Interactive CLI (`main.py`):** Uses structural pattern matching (`match / case`) and EAFP exception handling (`try / except`) for resilient menu navigation.

## Project Structure

```text
PythonInventoryManager/
├── main.py          # CLI menu loop and user interaction routing
├── items.py         # Abstract Item base class and concrete item subclasses
├── itemfactory.py   # Factory class for constructing item subclasses
├── inventory.py     # Inventory repository managing storage, IDs, and queries
└── .gitignore       # Excludes local virtual environment and IDE files
