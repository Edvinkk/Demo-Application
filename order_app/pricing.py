"""Money uses integer cents."""
def calculate_subtotal(items):
    #Reject an empty order.
    if not items:
        raise ValueError("An order must contain items.")
    
    #Start the basket total at zero cents.
    total = 0
    for item in items:
        #Read the price and quantity for this item.
        price, quantity = item["price_cents"], item["quantity"]
        
        #Prices must be whole cents and cannot be negative.
        if type(price) is not int or price < 0:
            raise ValueError("Price must be non-negative integer cents.")
        
        #Reject zero, negative or non-integer quantities, including booleans.
        if type(quantity) is not int or quantity <= 0:
            raise ValueError("Quantity must be a positive integer.")
        
        #Add the cost of all units of this item.
        total += price * quantity
    
    return total


def calculate_discount(subtotal, percent):
    
    #Check the subtotal before calculating a discount.
    if type(subtotal) is not int or subtotal < 0:
        raise ValueError("Invalid subtotal.")
    
    #Only allow whole percentage discounts between 0 and 100.
    if type(percent) is not int or not 0 <= percent <= 100:
        raise ValueError("Discount must be a whole percentage from 0 to 100.")
    
    # Round half a cent upwards.
    return (subtotal * percent + 50) // 100


def calculate_delivery(discounted_total):
    #Check that the discounted amount is valid.
    if type(discounted_total) is not int or discounted_total < 0:
        raise ValueError("Invalid total.")
    
    #Delivery is free at 50 euro or more after discounts.
    if discounted_total >= 5000:
        return 0
    
    #Otherwise charge 5 euro for delivery.
    return 500
