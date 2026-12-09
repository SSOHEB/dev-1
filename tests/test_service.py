import pytest

from dispatch import plan_order


@pytest.mark.parametrize(("units", "expected"), [(0, 0), (12, 1), (24, 2), (25, 3)])
def test_split_shipment(units, expected):
    result = plan_order(units, 12)
    assert result["cartons"] == expected


@pytest.mark.parametrize(("units", "capacity"), [(-1, 12), (3, 0)])
def test_invalid_dimensions(units, capacity):
    with pytest.raises(ValueError):
        plan_order(units, capacity)
