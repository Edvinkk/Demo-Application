import pytest

from order_app.inventory import validate_stock


#An order should be accepted when enough stock is available.
def test_enough_stock():
    items = [
        {"sku": "BOOK", "quantity": 2},
    ]
    stock = {"BOOK": 10}

    validate_stock(items, stock)


#Ordering exactly the available stock should be allowed.
def test_exact_stock():
    items = [
        {"sku": "BOOK", "quantity": 10},
    ]
    stock = {"BOOK": 10}

    validate_stock(items, stock)


#An order exceeding the available stock should be rejected.
def test_insufficient_stock():
    items = [
        {"sku": "BOOK", "quantity": 11},
    ]
    stock = {"BOOK": 10}

    with pytest.raises(ValueError, match="Insufficient stock"):
        validate_stock(items, stock)


#A product missing from the inventory should be rejected.
def test_unknown_product():
    items = [
        {"sku": "PEN", "quantity": 1},
    ]
    stock = {"BOOK": 10}

    with pytest.raises(ValueError, match="Unknown product"):
        validate_stock(items, stock)


#Repeated product lines must be added together before checking stock.
def test_repeated_product_exceeds_stock():
    items = [
        {"sku": "BOOK", "quantity": 3},
        {"sku": "BOOK", "quantity": 3},
    ]
    stock = {"BOOK": 5}

    with pytest.raises(ValueError, match="Insufficient stock"):
        validate_stock(items, stock)


#Repeated product lines should be accepted when their total fits.
def test_repeated_product_with_enough_stock():
    items = [
        {"sku": "BOOK", "quantity": 2},
        {"sku": "BOOK", "quantity": 3},
    ]
    stock = {"BOOK": 5}

    validate_stock(items, stock)


#A zero quantity should be rejected.
def test_zero_quantity():
    items = [
        {"sku": "BOOK", "quantity": 0},
    ]
    stock = {"BOOK": 10}

    with pytest.raises(ValueError, match="Quantity"):
        validate_stock(items, stock)


#Negative stock values should be rejected.
def test_negative_stock():
    items = [
        {"sku": "BOOK", "quantity": 1},
    ]
    stock = {"BOOK": -5}

    with pytest.raises(ValueError, match="Invalid stock"):
        validate_stock(items, stock)


#Checking availability should leave the stock unchanged.
def test_stock_unchanged():
    items = [
        {"sku": "BOOK", "quantity": 2},
    ]
    stock = {"BOOK": 10}

    validate_stock(items, stock)

    assert stock == {"BOOK": 10}