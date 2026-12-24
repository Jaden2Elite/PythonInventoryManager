from items import Item

class Inventory:
    max_id: int = 999

    def __init__(self) -> None:
        self._items: dict[str, Item] = {}
        self._next_id: int = 1

    def add_item(self, item: Item) -> str:
        if self._next_id > self.max_id:
            raise OverflowError("Maximum limit of 999 item reached.")
        item_id = f"{self._next_id:03}"
        self._items[item_id] = item
        self._next_id += 1
        return item_id

    def remove_item(self, item_id: str) -> Item:
        normalized_id = self._normalize_id(item_id)
        if normalized_id not in self._items:
            raise KeyError(f"Item ID '{normalized_id}' not found.")
        return self._items.pop(normalized_id)

    def get_item(self, item_id: str) -> Item | None:
        normalized_id = self._normalize_id(item_id)
        return self._items.get(normalized_id)

    def get_all_items(self) -> dict[str, Item]:
        return dict(self._items)

    def get_total_inventory_value(self) -> float:
        return sum(item.total_value() for item in self._items.values())

    @staticmethod
    def _normalize_id(raw_id: str) -> str:
        cleaned = raw_id.strip()
        if not cleaned.isdigit():
            raise ValueError(f"Invalid ID '{raw_id}': must be a number.")
        return cleaned.zfill(3)
