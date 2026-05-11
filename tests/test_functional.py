from src.manager import Manager
from src.models import Parameters


def test_total_due_pln():
    manager = Manager(Parameters())
    apartment_settlement = manager.get_settlement('apart-polanka', 2025, 1)
    assert apartment_settlement is not None
    
    tenant_settlements = manager.create_tenants_settlements(apartment_settlement)
    assert isinstance(tenant_settlements, list)
    assert len(tenant_settlements) > 0

    total_due = sum(ts.total_due_pln for ts in tenant_settlements)
    assert total_due == apartment_settlement.total_due_pln
    assert total_due == manager.get_apartment_costs('apart-polanka', 2025, 1)