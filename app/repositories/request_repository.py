from app.repositories.database import connect
class RequestRepository:
    def __init__(self, db_path="service_center.db"): self.db_path=db_path
    def add(self, client_id, equipment, problem, created_at):
        with connect(self.db_path) as c:
            return c.execute("INSERT INTO service_requests(client_id,equipment,problem,created_at) VALUES(?,?,?,?)",(client_id,equipment,problem,created_at)).lastrowid
    def get(self, ident):
        with connect(self.db_path) as c:
            r=c.execute("SELECT * FROM service_requests WHERE id=?",(ident,)).fetchone()
            return dict(r) if r else None
    def list_all(self):
        with connect(self.db_path) as c: return [dict(r) for r in c.execute("SELECT * FROM service_requests ORDER BY id DESC")]
    def set_status(self, ident, status):
        with connect(self.db_path) as c:
            return c.execute("UPDATE service_requests SET status=? WHERE id=?",(status,ident)).rowcount > 0
