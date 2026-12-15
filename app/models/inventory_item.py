from dataclasses import dataclass
@dataclass
class InventoryItem:
    id: int | None
    name: str
    quantity: int
    unit: str = "шт."
