from abc import ABC, abstractmethod

class Item(ABC):
    def __init__(self, name: str, price: float, quantity: int) -> None:
        self.name = name
        self.price = price
        self.quantity = quantity

    def total_value(self) -> float:
        return self.price * self.quantity

    def summary(self) -> str:
        return f"{self.name} | Qty: {self.quantity} @ ${self.price:.2f} | Subtotal: ${self.total_value():.2f}"

    @abstractmethod
    def details(self) -> str:
        pass

class ElectronicItem(Item):
    def __init__(self, name: str, price: float, quantity: int, warranty_months: int = 12) -> None:
        super().__init__(name, price, quantity)
        self.warranty_months = warranty_months

    def details(self) -> str:
        return f"[Electronic] {self.summary()} | Warranty: {self.warranty_months} months"

class PerishableItem(Item):
    def __init__(self, name: str, price: float, quantity: int, expiration_date: str = "next week") -> None:
        super().__init__(name, price, quantity)
        self.expiration_date = expiration_date

    def details(self) -> str:
        return f"[Perishable] {self.summary()} | Expires: {self.expiration_date}"

class ClothingItem(Item):
    def __init__(self, name: str, price: float, quantity: int, clothing_material: str = "fabric") -> None:
        super().__init__(name, price, quantity)
        self.clothing_material = clothing_material

    def details(self) -> str:
        return f"[Clothing] {self.summary()} | Material: {self.clothing_material}"
