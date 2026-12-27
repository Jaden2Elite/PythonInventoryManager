from items import Item, ElectronicItem, PerishableItem, ClothingItem
import sqlite3

class Inventory:
    max_id: int = 999

    def __init__(self, db_path: str = "inventory.db") -> None:
        self._db_path: str = db_path
        self._create_table()

    def _connect(self) -> sqlite3.Connection:
        conn = sqlite3.connect(self._db_path)
        conn.row_factory = sqlite3.Row
        return conn

    def _create_table(self) -> None:
        sql = """
        CREATE TABLE IF NOT EXISTS items (item_id INTEGER PRIMARY KEY AUTOINCREMENT,
            item_type TEXT NOT NULL,
            name TEXT NOT NULL,
            price REAL NOT NULL CHECK ( price >= 0 ),
            quantity INTEGER NOT NULL CHECK ( quantity >= 0 ),
            warranty_months INTEGER,
            expiration_date TEXT,
            clothing_material TEXT);
        """
        with self._connect() as conn:
            conn.execute(sql)

    def add_item(self, item: Item) -> str:
        warranty = None
        expiration = None
        clothing = None
        if isinstance(item, ElectronicItem):
            item_type = "electronic"
            warranty = item.warranty_months
        elif isinstance(item, PerishableItem):
            item_type = "perishable"
            expiration = item.expiration_date
        elif isinstance(item, ClothingItem):
            item_type = "clothing"
            clothing = item.clothing_material
        else:
            raise TypeError("Unsupported item type")

        sql = """INSERT INTO items (item_type, name, price, quantity,
        warranty_months, expiration_date, clothing_material) VALUES (?, ?, ?, ?, ?, ?, ?)"""
        with self._connect() as conn:
            cursor = conn.execute(sql, (item_type, item.name, item.price,
                               item.quantity, warranty, expiration, clothing))
            new_id = cursor.lastrowid
            if new_id is None:
                raise RuntimeError("Failed to retrieve new item ID.")
            return f"{new_id:03}"

    @staticmethod
    def _row_to_item( row: sqlite3.Row) -> Item:
        match row["item_type"]:
            case "electronic":
                return ElectronicItem(
                    row["name"], row["price"], row["quantity"], row["warranty_months"]
                )
            case "perishable":
                return PerishableItem(
                    row["name"], row["price"], row["quantity"], row["expiration_date"]
                )
            case "clothing":
                return ClothingItem(
                    row["name"], row["price"], row["quantity"], row["clothing_material"]
                )
            case _:
                raise ValueError(f"Unknown item type in database: {row['item_type']}")


    def remove_item(self, item_id: str) -> Item:
        item = self.get_item(item_id)
        normalized_id = self._normalize_id(item_id)
        if item is None:
            raise KeyError(f"Item {normalized_id} not found")
        numeric_id = int(normalized_id)
        sql = """DELETE FROM items WHERE item_id = ?"""
        with self._connect() as conn:
            conn.execute(sql, (numeric_id,))
        return item


    def get_item(self, item_id: str) -> Item | None:
        normalized_id = self._normalize_id(item_id)
        numeric_id = int(normalized_id)
        sql = """SELECT * FROM items WHERE item_id = ?"""
        with self._connect() as conn:
            row = conn.execute(sql, (numeric_id,)).fetchone()
            if row is None:
                return None
            return self._row_to_item(row)

    def get_all_items(self) -> dict[str, Item]:
        sql = """SELECT * FROM items ORDER BY item_id"""
        with self._connect() as conn:
            rows = conn.execute(sql).fetchall()
        return {f"{row['item_id']:03}": self._row_to_item(row) for row in rows}

    def get_total_inventory_value(self) -> float:
        return sum(item.total_value() for item in self.get_all_items().values())

    @staticmethod
    def _normalize_id(raw_id: str) -> str:
        cleaned = raw_id.strip()
        if not cleaned.isdigit():
            raise ValueError(f"Invalid ID '{raw_id}': must be a number.")
        return cleaned.zfill(3)
