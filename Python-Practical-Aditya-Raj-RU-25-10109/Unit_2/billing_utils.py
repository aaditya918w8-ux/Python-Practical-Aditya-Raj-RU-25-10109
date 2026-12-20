# Name: Aditya Raj | Roll No: RU-25-10109 | Unit: 2 | Question: 2.1 (helper module)
"""Helper functions for the retail billing system."""
import math

GST_RATE = 0.18


def tiered_discount(subtotal):
    """Return discount rate based on bill amount."""
    if subtotal >= 5000:
        return 0.15
    if subtotal >= 2000:
        return 0.10
    if subtotal >= 1000:
        return 0.05
    return 0.0


def calculate_gst(amount, rate=GST_RATE):
    return round(amount * rate, 2)


def round_up_to_rupee(amount):
    return math.ceil(amount)


def print_invoice(cart, inventory, timestamp, promo_hits, totals):
    print("\n" + "=" * 58)
    print("              RETAIL STORE - TAX INVOICE")
    print(f"  Date/Time: {timestamp}")
    print("=" * 58)
    print(f"{'Code':<6}{'Item':<18}{'Qty':>4}{'Price':>10}{'Amount':>12}")
    print("-" * 58)
    for code, qty in cart:
        item = inventory[code]
        print(f"{code:<6}{item['name']:<18}{qty:>4}{item['price']:>10.2f}"
              f"{item['price'] * qty:>12.2f}")
    print("-" * 58)
    print(f"{'Subtotal':<40}{totals['subtotal']:>18.2f}")
    print(f"{'Discount (' + str(int(totals['rate'] * 100)) + '%)':<40}{-totals['discount']:>18.2f}")
    print(f"{'GST (18%)':<40}{totals['gst']:>18.2f}")
    print(f"{'GRAND TOTAL':<40}{totals['grand']:>18}")
    print("=" * 58)
    print("Promotional items purchased:", sorted(promo_hits) if promo_hits else "None")
