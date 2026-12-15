import pytest
from app.repositories.database import initialize
from app.repositories.client_repository import ClientRepository
from app.repositories.request_repository import RequestRepository
from app.services.request_service import RequestService
def test_request_lifecycle(tmp_path):
    db=tmp_path/"test.db"; initialize(db); clients=ClientRepository(db)
    cid=clients.add("Петров Пётр","123"); repo=RequestRepository(db)
    svc=RequestService(repo,clients); rid=svc.create_request(cid,"Ноутбук","Не включается")
    svc.change_status(rid,"В диагностике")
    assert repo.get(rid)["status"]=="В диагностике"
def test_unknown_client_rejected(tmp_path):
    db=tmp_path/"test.db"; initialize(db)
    with pytest.raises(ValueError): RequestService(RequestRepository(db),ClientRepository(db)).create_request(999,"ПК","Не работает")
