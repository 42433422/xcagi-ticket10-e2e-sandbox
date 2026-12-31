import logic


def test_inventory_total_sums_quantities():
    assert logic.total([3, 4]) == 7


def test_inventory_total_multiple_skus():
    assert logic.total([5, 2, 8]) == 15
