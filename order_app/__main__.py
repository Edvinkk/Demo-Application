from decimal import Decimal, InvalidOperation

from order_app.orders import create_order_summary


def main():
    print("Order Calculator")
    print("----------------")

    try:
        #Get the product details from the user.
        product_code = input("Product code: ").strip().upper()

        if not product_code:
            raise ValueError("Product code cannot be empty.")

        price_euros = Decimal(input("Price per item in euro: ").strip())

        #Check the price before converting it into cents.
        if not price_euros.is_finite() or price_euros < 0:
            raise ValueError("Enter a valid non-negative price.")

        price_in_cents = price_euros * 100

        if price_in_cents != price_in_cents.to_integral_value():
            raise ValueError("The price can have at most two decimal places.")

        price_cents = int(price_in_cents)

        #Get whole numbers for quantity, stock and discount.
        quantity = int(input("Quantity to order: "))
        available_stock = int(input("Available stock: "))
        discount_percent = int(input("Discount percentage (0 to 100): "))

        #Build the order using the entered values.
        items = [
            {
                "sku": product_code,
                "price_cents": price_cents,
                "quantity": quantity,
            }
        ]

        stock = {
            product_code: available_stock,
        }

        #Check the order and calculate the final cost.
        summary = create_order_summary(
            items,
            stock,
            discount_percent,
        )

    except (ValueError, InvalidOperation) as error:
        print(f"\nCould not calculate the order: {error}")
        return

    #Display each amount with a clear label.
    print("\nOrder Summary")
    print("-------------")

    labels = {
        "subtotal_cents": "Subtotal",
        "discount_cents": "Discount",
        "delivery_cents": "Delivery",
        "total_cents": "Total",
    }

    for field, label in labels.items():
        amount = summary[field]

        euros = amount // 100
        cents = amount % 100

        print(f"{label}: EUR {euros}.{cents:02d}")

if __name__ == "__main__":
    main()