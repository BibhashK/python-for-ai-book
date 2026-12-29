"""Topic 59. This test should FAIL: it finds the bug in line 2 of the book.
Run it with:  pytest apps/tip_with_bug.py
The fixed version is tests/test_tip.py"""
def tip_total(bill, percent=10):
    return bill + percent

def test_small_bill():
    assert tip_total(100) == 110

def test_large_bill():
    assert tip_total(200) == 220
