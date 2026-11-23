from order_app.pricing import calculate_subtotal, calculate_discount, calculate_delivery
from order_app.inventory import validate_stock


def create_order_summary(items, stock, discount_percent=0):
    """Create a quotation without reserving or deducting stock."""
    
    #Validate the items and calculate their combined price.
    subtotal = calculate_subtotal(items)
    
    #Check product availability before completing the quotation.
    validate_stock(items, stock)
    
    #Calculate how many cents to subtract.
    discount = calculate_discount(subtotal, discount_percent)
    
    #Use the discounted subtotal to decide the delivery charge.
    delivery = calculate_delivery(subtotal - discount)
    
    #Return the breakdown with all amounts in cents.
    return {
        "subtotal_cents": subtotal,
        "discount_cents": discount,
        "delivery_cents": delivery,
        "total_cents": subtotal - discount + delivery,
    }
