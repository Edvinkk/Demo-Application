import pytest

from order_app.orders import create_order_summary


#Check the complete summary for an order below 50 euro.
def test_order_with_delivery():
    items = [
        {"sku": "BOOK", "price_cents": 2000, "quantity": 2},
    ]
    stock = {"BOOK": 10}

    summary = create_order_summary(items, stock)

    assert summary == {
        "subtotal_cents": 4000,
        "discount_cents": 0,
        "delivery_cents": 500,
        "total_cents": 4500,
    }


#An order of exactly 50 euro should receive free delivery.
def test_order_with_free_delivery():
    items = [
        {"sku": "BOOK", "price_cents": 2500, "quantity": 2},
    ]
    stock = {"BOOK": 10}

    summary = create_order_summary(items, stock)

    assert summary == {
        "subtotal_cents": 5000,
        "discount_cents": 0,
        "delivery_cents": 0,
        "total_cents": 5000,
    }


#The discount should be applied before calculating delivery.
def test_discount_changes_delivery():
    items = [
        {"sku": "BOOK", "price_cents": 2500, "quantity": 2},
    ]
    stock = {"BOOK": 10}

    summary = create_order_summary(items, stock, discount_percent=10)

    assert summary == {
        "subtotal_cents": 5000,
        "discount_cents": 500,
        "delivery_cents": 500,
        "total_cents": 5000,
    }


#Check that different products are included in the same total.
def test_order_with_multiple_products():
    items = [
        {"sku": "BOOK", "price_cents": 2000, "quantity": 2},
        {"sku": "PEN", "price_cents": 500, "quantity": 3},
    ]
    stock = {
        "BOOK": 10,
        "PEN": 20,
    }

    summary = create_order_summary(items, stock)

    assert summary == {
        "subtotal_cents": 5500,
        "discount_cents": 0,
        "delivery_cents": 0,
        "total_cents": 5500,
    }


#The complete order should be rejected if stock is insufficient.
def test_order_with_insufficient_stock():
    items = [
        {"sku": "BOOK", "price_cents": 2000, "quantity": 3},
    ]
    stock = {"BOOK": 2}

    with pytest.raises(ValueError, match="Insufficient stock"):
        create_order_summary(items, stock)


#An empty order should be rejected.
def test_empty_order():
    with pytest.raises(ValueError):
        create_order_summary([], {})