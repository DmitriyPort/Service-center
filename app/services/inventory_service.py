class InventoryService:
    def __init__(self, repo): self.repo=repo
    def receive(self, ident, quantity):
        if quantity <= 0: raise ValueError("Количество должно быть положительным")
        return self.repo.change_quantity(ident,quantity)
    def issue(self, ident, quantity):
        if quantity <= 0: raise ValueError("Количество должно быть положительным")
        return self.repo.change_quantity(ident,-quantity)
