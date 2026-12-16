import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))
from app import PRODUCTS, rule6_check, rule7_check

def test_seeded_8():
    assert len(PRODUCTS) == 8

def test_compliant_product():
    p = PRODUCTS[0]
    assert rule6_check(p) == [] and rule7_check(p) == []

def test_short_weight_flagged():
    assert any("short" in i for i in rule7_check(PRODUCTS[1]))

def test_missing_fssai_flagged():
    assert any("FSSAI" in i for i in rule7_check(PRODUCTS[2]))

def test_missing_manufacturer_flagged():
    assert any("Manufacturer" in i for i in rule6_check(PRODUCTS[3]))
