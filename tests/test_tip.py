"""Topic 59, with the bug fixed. The version with the bug is apps/tip_with_bug.py"""


def tip_total(bill, percent=10):
    return bill + bill * percent / 100


def test_small_bill():
    assert tip_total(100) == 110


def test_large_bill():
    assert tip_total(200) == 220


def test_zero_bill():
    assert tip_total(0) == 0
