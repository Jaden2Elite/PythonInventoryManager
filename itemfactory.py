from items import Item, ElectronicItem, PerishableItem, ClothingItem

class ItemFactory:

    @staticmethod
    def create_item(item_type: str) -> Item:
        choice = item_type.strip().lower()

        if choice == "electronic":
            return ItemFactory._create_electronic()
        if choice == "perishable":
            return ItemFactory._create_perishable()
        if choice == "clothing":
            return ItemFactory._create_clothing()
        raise ValueError(f"Unknown item type: '{item_type}'")

    @staticmethod
    def _get_base_fields() -> tuple[str, float, int]:
        name = input("Enter a name: ").strip()
        price = float(input("Enter a price: "))
        quantity = int(input("Enter a quantity: "))
        return name, price, quantity

    @staticmethod
    def _create_electronic() -> ElectronicItem:
        name, price, quantity = ItemFactory._get_base_fields()
        warranty = int(input("Desired warranty length(months): "))
        return ElectronicItem(name, price, quantity, warranty_months = warranty)

    @staticmethod
    def _create_perishable() -> PerishableItem:
        name, price, quantity = ItemFactory._get_base_fields()
        expiration = input("Expected expiration date(M/D/Y): ")
        return PerishableItem(name, price, quantity, expiration_date = expiration)

    @staticmethod
    def _create_clothing() -> ClothingItem:
        name, price, quantity = ItemFactory._get_base_fields()
        material = input("What is the material of your clothing item: ")
        return ClothingItem(name, price, quantity, clothing_material = material)