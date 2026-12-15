from app.repositories.database import connect
class InventoryRepository:
    def __init__(self, db_path="service_center.db"): self.db_path=db_path
    def add(self, name, quantity, unit="шт."):
        if quantity < 0: raise ValueError("Количество не может быть отрицательным")
        with connect(self.db_path) as c:
            return c.execute("INSERT INTO inventory(name,quantity,unit) VALUES(?,?,?)",(name,quantity,unit)).lastrowid
    def get(self, ident):
        with connect(self.db_path) as c:
            r=c.execute("SELECT * FROM inventory WHERE id=?",(ident,)).fetchone()
            return dict(r) if r else None
    def change_quantity(self, ident, delta):
        with connect(self.db_path) as c:
            r=c.execute("SELECT quantity FROM inventory WHERE id=?",(ident,)).fetchone()
            if not r: return False
            if r["quantity"]+delta < 0: raise ValueError("Недостаточно деталей на складе")
            c.execute("UPDATE inventory SET quantity=? WHERE id=?",(r["quantity"]+delta,ident))
            return True
