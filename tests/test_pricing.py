import pytest

from order_app.pricing import (
    calculate_subtotal,
    calculate_discount,
    calculate_delivery,
)


#Check that prices are multiplied by quantities and added together.
def test_calculate_subtotal():
    items = [
        {"sku": "BOOK", "price_cents": 2000, "quantity": 2},
        {"sku": "PEN", "price_cents": 500, "quantity": 3},
    ]

    result = calculate_subtotal(items)

    assert result == 5500


#An empty order should be rejected.
def test_empty_order():
    with pytest.raises(ValueError):
        calculate_subtotal([])


#A negative price should be rejected.
def test_negative_price():
    items = [
        {"sku": "BOOK", "price_cents": -2000, "quantity": 1},
    ]

    with pytest.raises(ValueError):
        calculate_subtotal(items)


#An item must have a quantity greater than zero.
def test_zero_quantity():
    items = [
        {"sku": "BOOK", "price_cents": 2000, "quantity": 0},
    ]

    with pytest.raises(ValueError):
        calculate_subtotal(items)


#Check that a 10 percent discount on 50 euro equals 5 euro.
def test_calculate_discount():
    result = calculate_discount(5000, 10)

    assert result == 500


#A zero percent discount should subtract nothing.
def test_zero_discount():
    result = calculate_discount(5000, 0)

    assert result == 0


#A 100 percent discount should cover the whole subtotal.
def test_full_discount():
    result = calculate_discount(5000, 100)

    assert result == 5000


#Check that half a cent is rounded upwards.
def test_discount_rounding():
    result = calculate_discount(105, 10)

    assert result == 11


#Discounts above 100 percent should be rejected.
def test_discount_above_limit():
    with pytest.raises(ValueError):
        calculate_discount(5000, 101)


#Negative discounts should be rejected.
def test_negative_discount():
    with pytest.raises(ValueError):
        calculate_discount(5000, -10)


#An order one cent below 50 euro should pay 5 euro delivery.
def test_delivery_below_threshold():
    result = calculate_delivery(4999)

    assert result == 500


#An order of exactly 50 euro should qualify for free delivery.
def test_delivery_at_threshold():
    result = calculate_delivery(5000)

    assert result == 0


#An order above 50 euro should also qualify for free delivery.
def test_delivery_above_threshold():
    result = calculate_delivery(5001)

    assert result == 0