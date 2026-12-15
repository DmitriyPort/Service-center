import pytest
from app.repositories.database import initialize
from app.repositories.client_repository import ClientRepository
from app.services.client_service import ClientService
def test_client_creation(tmp_path):
    db=tmp_path/"test.db"; initialize(db)
    ident=ClientService(ClientRepository(db)).create_client("Иванов Иван","+79990000000")
    assert ClientRepository(db).get(ident)["full_name"]=="Иванов Иван"
def test_client_validation(tmp_path):
    db=tmp_path/"test.db"; initialize(db)
    with pytest.raises(ValueError): ClientService(ClientRepository(db)).create_client(" ","123")
