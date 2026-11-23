def validate_stock(items, stock):
    """Check combined demand without changing inventory."""
    
    #Track the total quantity requested for each product.
    demand = {}
    
    for item in items:
        sku, quantity = item["sku"], item["quantity"]
        
        #Reject zero, negative or non-integer quantities, including booleans.
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")
        
        #Check that this product exists in the inventory.
        if sku not in stock:
            raise ValueError(f"Unknown product: {sku}")
        
        #Available stock must be a non-negative whole number.
        if type(stock[sku]) is not int or stock[sku] < 0:
            raise ValueError(f"Invalid stock: {sku}")
        
        #Combine repeated product lines so they cannot exceed stock.
        demand[sku] = demand.get(sku, 0) + quantity
    
    for sku, quantity in demand.items():
        #Reject orders requesting more units than are available.
        if quantity > stock[sku]:
            raise ValueError(f"Insufficient stock: {sku}")
