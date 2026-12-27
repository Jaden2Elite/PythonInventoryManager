import os
import unittest
from inventory import Inventory
from items import ElectronicItem, PerishableItem, ClothingItem


class TestInventory(unittest.TestCase):
    def setUp(self) -> None:
        self.test_db = "test_inventory.db"
        self.inventory = Inventory(db_path=self.test_db)

    def tearDown(self) -> None:
        if os.path.exists(self.test_db):
            os.remove(self.test_db)

    def test_add_and_get_all_subclasses(self) -> None:
        laptop = ElectronicItem("Laptop", 1000.0, 2, warranty_months=24)
        milk = PerishableItem("Milk", 4.50, 3, expiration_date="2026-12-31")
        hoodie = ClothingItem("Hoodie", 50.0, 1, clothing_material="cotton")

        id1 = self.inventory.add_item(laptop)
        id2 = self.inventory.add_item(milk)
        id3 = self.inventory.add_item(hoodie)

        fetched1 = self.inventory.get_item(id1)
        fetched2 = self.inventory.get_item(id2)
        fetched3 = self.inventory.get_item(id3)

        self.assertIsInstance(fetched1, ElectronicItem)
        self.assertEqual(fetched1.name, "Laptop")
        self.assertEqual(fetched1.warranty_months, 24)

        self.assertIsInstance(fetched2, PerishableItem)
        self.assertEqual(fetched2.expiration_date, "2026-12-31")

        self.assertIsInstance(fetched3, ClothingItem)
        self.assertEqual(fetched3.clothing_material, "cotton")

    def test_remove_item(self) -> None:
        phone = ElectronicItem("Phone", 500.0, 1, warranty_months=12)
        item_id = self.inventory.add_item(phone)

        removed = self.inventory.remove_item(item_id)
        self.assertEqual(removed.name, "Phone")
        self.assertIsNone(self.inventory.get_item(item_id))

    def test_get_all_items_and_total_value(self) -> None:
        self.inventory.add_item(ElectronicItem("Monitor", 200.0, 2))
        self.inventory.add_item(ClothingItem("Hat", 25.0, 4))

        all_items = self.inventory.get_all_items()
        self.assertEqual(len(all_items), 2)
        self.assertAlmostEqual(self.inventory.get_total_inventory_value(), 500.0)

    def test_missing_id_raises_key_error(self) -> None:
        with self.assertRaises(KeyError):
            self.inventory.remove_item("999")

    def test_invalid_id_raises_value_error(self) -> None:
        with self.assertRaises(ValueError):
            self.inventory.get_item("abc")


if __name__ == "__main__":
    unittest.main()
