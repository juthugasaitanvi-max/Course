def calculate_total(price, quantity):
    return price * quantity

def add_tax(amount):
    return amount * 1.08   # 8% tax (placeholder)

def print_bill(item, price, quantity):
    subtotal = calculate_total(price, quantity)
    total = add_tax(subtotal)
    print("Art Supplies Bill")
    print(item, "x", quantity, "=", subtotal)
    print("Total with tax:", round(total, 2))

print_bill("Paint set", 12.50, 3)