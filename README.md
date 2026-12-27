Python Inventory Manager

A modular command-line inventory management application built in Python using object-oriented design patterns, SQLite database persistence, strict type hinting, and automated unit testing.

Features

• Polymorphic Item Hierarchy (items.py): Uses an Abstract Base Class (Item) with concrete subclasses (ElectronicItem, PerishableItem, ClothingItem) that implement custom detail formatting while sharing total value and summary calculations.
• Factory Creation Pattern (itemfactory.py): Encapsulates item instantiation and user prompts per item category, keeping menu routing decoupled from object construction.
• Repository / DAO Storage with SQLite (inventory.py): Persists inventory records in a local SQLite database (inventory.db) using parameterized queries, Single Table Inheritance, zero-padded 3-digit display IDs (001–999), ID normalization, and total inventory valuation.
• Interactive CLI (main.py): Uses structural pattern matching (match / case) and EAFP exception handling (try / except) for resilient menu navigation.
• Automated Unit Testing (test_inventory.py): Covers CRUD persistence, subclass reconstruction, total valuation, and invalid/missing ID error handling using Python's built-in unittest framework and isolated temporary databases.

Project Structure

Show Code
Download diagram SVG

How to Run

1. Clone the repository:bash
git clone https://github.com
cd PythonInventoryManager
Use code with caution.
2. Run the application (requires Python 3.10+):bash
python3 main.py
Use code with caution.
3. Run the automated test suite:bash
python3 -m unittest test_inventory.py
Use code with caution.
