from itemfactory import ItemFactory
from inventory import Inventory

def menu_logic(operation: int, inventory: Inventory) -> bool:
    match operation:
        case 1:
            try:
                item_type = input("What type of item would you like to add (electronic/perishable/clothing): ")
                new_item = ItemFactory.create_item(item_type)
                item_id = inventory.add_item(new_item)
                print(f"Added! Item ID: {item_id}")
            except (ValueError, OverflowError) as e:
                print(e)

        case 2:
            try:
                raw_id = input("Enter the ID of the item to remove: ")
                removed = inventory.remove_item(raw_id)
                print(f"Removed: {removed.summary()}")
            except ValueError as e:
                print(e)
            except KeyError as e:
                print(e.args[0])

        case 3:
            all_items = inventory.get_all_items()
            if not all_items:
                print("Inventory is empty.")
            else:
                for item_id, item in all_items.items():
                    print(f"[{item_id}] {item.summary()}")
                print(f"Total Inventory Value: ${inventory.get_total_inventory_value():.2f}")

        case 4:
            try:
                raw_id = input("Enter item ID to view details: ")
                item = inventory.get_item(raw_id)
                if item is None:
                    print(f"No item found with ID '{raw_id}'.")
                else:
                    print(item.details())
            except ValueError as e:
                print(e)

        case 5:
            query = input("Enter item name to search: ").strip().lower()
            matches = [
                (item_id, item)
                for item_id, item in inventory.get_all_items().items()
                if query in item.name.lower()
            ]
            if not matches:
                print(f"No items matching '{query}'.")
            else:
                for item_id, item in matches:
                    print(f"[{item_id}] {item.summary()}")

        case 6:
            print("Exiting Inventory Manager.")
            return False

        case _:
            print("Invalid option. Please choose a number from 1 to 6.")

    return True

def display_menu(inventory: Inventory) -> None:
    is_running: bool = True
    while is_running:
        print("********************")
        print(" INVENTORY MANAGER")
        print("********************")
        print("1. Add Item")
        print("2. Remove Item")
        print("3. Display Inventory")
        print("4. View Item Details")
        print("5. Search for Item")
        print("6. Exit")
        try:
            operation = int(input("Enter your choice: "))
        except ValueError:
            print("Please enter a valid operation (number)")
            continue
        is_running = menu_logic(operation, inventory)

def main() -> None:
    inventory = Inventory()
    display_menu(inventory)

if __name__ == "__main__":
    main()
