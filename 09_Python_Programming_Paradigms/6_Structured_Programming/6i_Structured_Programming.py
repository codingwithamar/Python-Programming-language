# =============================================================================
# Author  : codingwithamar@gmail.com
# File    : 6i_Structured_Programming.py
# Path    : Python-Programming-Language/09_Python_Programming_Paradigms/6_Structured _Programming/6i_Structured_Programming.py
# Subject : Python Programming Paradigms
# Description : Structured Programming - Advanced Example
# =============================================================================

# ==========================================
# ORDER PROCESSING AND INVENTORY MANAGEMENT
# ==========================================

# Initial inventory
inventory = {
    "laptop": {"price": 45000, "stock": 5},
    "mouse": {"price": 500, "stock": 20},
    "keyboard": {"price": 1500, "stock": 10}
}

# Customer orders
orders = [
    {"product": "laptop", "quantity": 2},
    {"product": "mouse", "quantity": 3},
    {"product": "keyboard", "quantity": 12},
    {"product": "monitor", "quantity": 1}
]

# Calculate discount
def calculate_discount(amount):

    if amount >= 5000:
        discount = amount * 0.10

    elif amount >= 2000:
        discount = amount * 0.05

    else:
        discount = 0

    return discount

# Process an individual order
def process_order(order):

    product = order["product"]
    quantity = order["quantity"]

    # Validate product
    if product not in inventory:
        print(f"Rejected: {product} is unavailable.")
        return 0, False

    # Validate quantity
    if quantity <= 0:
        print("Rejected: Invalid quantity.")
        return 0, False

    # Check stock availability
    available_stock = inventory[product]["stock"]

    if quantity > available_stock:
        print(f"Rejected: Insufficient stock for {product}.")
        return 0, False

    # Calculate order amount
    price = inventory[product]["price"]
    subtotal = price * quantity

    # Calculate discount
    discount = calculate_discount(subtotal)

    # Calculate tax after discount
    taxable_amount = subtotal - discount
    tax = taxable_amount * 0.05

    # Calculate final amount
    total = taxable_amount + tax

    # Update inventory
    inventory[product]["stock"] -= quantity

    # Display order details
    print(f"\nProduct: {product}")
    print(f"Quantity: {quantity}")
    print(f"Subtotal: ₹{subtotal:.2f}")
    print(f"Discount: ₹{discount:.2f}")
    print(f"Tax: ₹{tax:.2f}")
    print(f"Final Amount: ₹{total:.2f}")

    return total, True

# Main program
def main():

    total_revenue = 0
    successful_orders = 0
    rejected_orders = 0

    print("========== ORDER PROCESSING ==========")

    # Process all customer orders
    for order in orders:

        amount, success = process_order(order)

        # Update order statistics
        if success:
            total_revenue += amount
            successful_orders += 1

        else:
            rejected_orders += 1

    # Generate final report
    print("\n========== SALES REPORT ==========")

    print(f"Successful Orders: {successful_orders}")
    print(f"Rejected Orders: {rejected_orders}")
    print(f"Total Revenue: ₹{total_revenue:.2f}")

    print("\n========== REMAINING INVENTORY ==========")

    for product, details in inventory.items():

        print(
            f"{product}: "
            f"{details['stock']} units remaining"
        )

# Program execution
if __name__ == "__main__":
    main()

