# Name: Aditya Raj | Roll No: RU-25-10109 | Unit: 2 | Question: 2.1
# Modular Retail Inventory & Billing System
import math
from datetime import datetime

import billing_utils as bu

inventory = {
    "P101": {"name": "Rice 5kg", "price": 320.0, "stock": 50, "category": "Grocery"},
    "P102": {"name": "Olive Oil 1L", "price": 650.0, "stock": 20, "category": "Grocery"},
    "P201": {"name": "Headphones", "price": 1499.0, "stock": 10, "category": "Electronics"},
    "P202": {"name": "Power Bank", "price": 999.0, "stock": 15, "category": "Electronics"},
    "P301": {"name": "T-Shirt", "price": 499.0, "stock": 30, "category": "Clothing"},
}
promo_items = {"P102", "P202", "P301"}      # set of promotional product codes


def show_inventory():
    print(f"\n{'Code':<7}{'Name':<16}{'Price':>9}{'Stock':>7}  Category")
    for code, d in inventory.items():
        print(f"{code:<7}{d['name']:<16}{d['price']:>9.2f}{d['stock']:>7}  {d['category']}")


def main():
    cart = []                                # list of (code, qty)
    show_inventory()
    print("\nEnter product code and quantity. Type 'done' as code to finish.")
    while True:
        code = input("Product code: ").strip().upper()
        if code == "DONE":
            break
        if code not in inventory:
            print("  Unknown product code.")
            continue
        try:
            qty = int(input("Quantity: "))
        except ValueError:
            print("  Quantity must be a number.")
            continue
        if qty <= 0 or qty > inventory[code]["stock"]:
            print(f"  Invalid quantity (available: {inventory[code]['stock']}).")
            continue
        cart.append((code, qty))
        inventory[code]["stock"] -= qty

    if not cart:
        print("Cart is empty. No bill generated.")
        return

    subtotal = sum(inventory[c]["price"] * q for c, q in cart)
    rate = bu.tiered_discount(subtotal)
    discount = round(subtotal * rate, 2)
    taxable = subtotal - discount
    gst = bu.calculate_gst(taxable)
    grand = bu.round_up_to_rupee(taxable + gst)

    purchased_codes = {c for c, _ in cart}                       # set
    purchased_categories = {inventory[c]["category"] for c in purchased_codes}
    promo_hits = purchased_codes & promo_items                   # intersection
    not_bought_promos = promo_items - purchased_codes            # difference

    totals = dict(subtotal=subtotal, rate=rate, discount=discount, gst=gst, grand=grand)
    stamp = datetime.now().strftime("%d-%b-%Y %H:%M:%S")
    bu.print_invoice(cart, inventory, stamp, promo_hits, totals)
    print("Unique categories purchased:", sorted(purchased_categories))
    print("Promo items you missed     :", sorted(not_bought_promos))
    print(f"(Total rounded using math.ceil: {math.ceil(taxable + gst)})")


if __name__ == "__main__":
    main()
