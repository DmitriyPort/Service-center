from app.repositories.database import initialize
from app.repositories.client_repository import ClientRepository
from app.repositories.request_repository import RequestRepository
from app.services.request_service import RequestService
def test_client_request_integration(tmp_path):
    db=tmp_path/"test.db"; initialize(db); clients=ClientRepository(db)
    cid=clients.add("Сидоров Сидор","70000000000"); repo=RequestRepository(db)
    rid=RequestService(repo,clients).create_request(cid,"Планшет","Не заряжается")
    assert repo.get(rid)["client_id"]==cid
