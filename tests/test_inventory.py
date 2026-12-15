import pytest
from app.repositories.database import initialize
from app.repositories.inventory_repository import InventoryRepository
from app.services.inventory_service import InventoryService
def test_stock_issue(tmp_path):
    db=tmp_path/"test.db"; initialize(db); repo=InventoryRepository(db)
    ident=repo.add("Дисплей",5); InventoryService(repo).issue(ident,2)
    assert repo.get(ident)["quantity"]==3
def test_stock_cannot_be_negative(tmp_path):
    db=tmp_path/"test.db"; initialize(db); repo=InventoryRepository(db)
    ident=repo.add("Аккумулятор",1)
    with pytest.raises(ValueError): InventoryService(repo).issue(ident,2)
