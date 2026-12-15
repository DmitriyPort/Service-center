from app.repositories.database import connect
class ClientRepository:
    def __init__(self, db_path="service_center.db"): self.db_path=db_path
    def add(self, full_name, phone, email=""):
        with connect(self.db_path) as c:
            return c.execute("INSERT INTO clients(full_name,phone,email) VALUES(?,?,?)",(full_name,phone,email)).lastrowid
    def get(self, ident):
        with connect(self.db_path) as c:
            r=c.execute("SELECT * FROM clients WHERE id=?",(ident,)).fetchone()
            return dict(r) if r else None
    def list_all(self):
        with connect(self.db_path) as c: return [dict(r) for r in c.execute("SELECT * FROM clients ORDER BY id")]
