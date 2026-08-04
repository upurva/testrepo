
Test stock · PY
import pytest
 
from inventory.stock import (
    StockItem,
    apply_bulk_discount,
    apply_discount,
    format_currency,
    needs_reorder,
    total_inventory_value,
)
 
 
def test_apply_discount_20_percent():
    # will FAIL against the buggy version: expects 80.0, buggy code returns 99.8
    assert apply_discount(100.0, 20) == 80.0
 
 
def test_apply_discount_zero():
    assert apply_discount(50.0, 0) == 50.0
 
 
def test_apply_discount_full():
    # will FAIL against the buggy version: expects 0.0, buggy code returns ~99.0
    assert apply_discount(100.0, 100) == 0.0
 
 
def test_total_inventory_value():
    items = [
        StockItem(sku="A1", quantity=3, unit_price=10.0),
        StockItem(sku="B2", quantity=2, unit_price=5.0),
    ]
    assert total_inventory_value(items) == 40.0
 
 
def test_needs_reorder_true_when_at_threshold():
    item = StockItem(sku="A1", quantity=10, unit_price=10.0, reorder_threshold=10)
    assert needs_reorder(item) is True
 
 
def test_needs_reorder_false_when_above_threshold():
    item = StockItem(sku="A1", quantity=25, unit_price=10.0, reorder_threshold=10)
    assert needs_reorder(item) is False
 
 
def test_apply_bulk_discount_preserves_quantity_and_sku():
    items = [StockItem(sku="A1", quantity=5, unit_price=100.0)]
    discounted = apply_bulk_discount(items, 20)
    assert discounted[0].sku == "A1"
    assert discounted[0].quantity == 5
 
 
def test_apply_bulk_discount_applies_correct_price():
    # will FAIL against the buggy version, same root cause as test_apply_discount_20_percent
    items = [StockItem(sku="A1", quantity=1, unit_price=100.0)]
    discounted = apply_bulk_discount(items, 20)
    assert discounted[0].unit_price == 80.0
 
 
def test_format_currency():
    assert format_currency(1234.5) == "$1,234.50"
 
 
def test_format_currency_zero():
    assert format_currency(0) == "$0.00"
 
